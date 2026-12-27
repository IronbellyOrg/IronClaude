415c3f0d7db3838d9d3f99e3b8385ce165c4ab47
Review one task for spec compliance.

Task brief: ## Task 5: Detect a broken run

Depends on: Task 1

In `.dev/eval-workspaces/exp-autonomy-suite/judge.py` add the BROKEN reasons of rows 1 and 3 of the outcome table (merged requirements, section 8) and the served-model fields (FR-15, FR-31). Source findings M8, M10, M13, M16, M20.
- `served` is the sorted list of distinct ids from the `served model=` lines of `proxy.log`.
- `served-model` (row 1): a served id is outside `claude-sonnet-5-6` and `claude-haiku-5-5`, or `run.json` says `live` is true and no served id is found. A run that is not live and served nothing is not broken: `served` is `null` with the reason that no model was contacted.
- The known-good marker (FR-31): a `proxy.log` line that holds the word `reference-calibration`. In arm `C2` such a line stands in place of a served model: `served` is `["reference-calibration"]` and the line gives no `served-model`. In every other arm such a line counts as a served id outside the allowed set and gives `served-model`. Part 03's stand-in must write a line with that word.
- `runner-crash` (row 1), three cases. `run.json` is missing or unreadable: the record is built from `started.json`, with `job`, `arm` and `repeat` read from the run id (`<job>-<arm>-<repeat>-<stamp>-<4 hex>`, split from the right, `.dev/eval-workspaces/exp-autonomy-suite/run.py:461`) and every other figure `null` with a reason. `run.json` is readable and `links.json` is missing: the copy of the run folder did not finish (`run.json` is written before the copy, `run.py:510-511`, and `links.json` last). A step has status `step-failed` and a `reason` that ends in `failed: <error type name>`: the runner caught its own error in the step loop (`run.py:327-331`); that step gives `runner-crash` and no `step-failed`.
- There is no `isolation` reason, for the cause given in Constraints.
- Row 3: `outage` when the last `result` record of a step's stream marks a service error (the one function named in Constraints), and `no-result` when a step exited non-zero, its stream has no `result` record and it reached no limit.
- `grader_model`: `claude-haiku-5-5` when it is among the served ids, else `null` with a reason.
- `invalid_grader_replies`: the number of rejection records in the review reports of the run. The report of a review step is the file inside `reports/<step>/` that has the file name of `report_path` in that step's `return-contract.yaml`; a rejection record is a line of it that is a JSON object with `"k": "grade-reject"`, or with `"k": "audit-raw"`, `valid` false and a `text` that is not blank (review M2: a rejected audit reply is stored this way, and a blank text means no reply came). Every such record counts, whatever its batch. The value is `null` with a reason when a started review step has no report file or no review step started, and 0 only when the report of every started review step was read and holds no rejection record (review M5).
- `review_failed`: true when a review step's report has `worker_status: failed`.

Tests go in `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py`; example and near-miss folders under `tests/judge_runs/`.

Acceptance criteria:
T5.AC1: A `proxy.log` with a served id outside the two allowed ids gives BROKEN `served-model`; a log with only the two allowed ids does not.
T5.AC2: A live run with an empty `proxy.log` is BROKEN `served-model`; a run with `live: false` and an empty log is not broken and has `served: null` with a reason.
T5.AC3: A run of arm `C2` whose `proxy.log` holds only a `reference-calibration` line is not broken and has `served: ["reference-calibration"]`; the same log in arm `B` gives BROKEN `served-model`.
T5.AC4: A folder with `started.json` and no `run.json` (saved with `_remove.txt`) gives BROKEN `runner-crash` and a record whose `job`, `arm` and `repeat` come from the run id and whose other figures are `null`.
T5.AC5: A folder with `run.json` and no `links.json` gives BROKEN `runner-crash`; the clean folder, which has `links.json`, does not.
T5.AC6: A step with status `step-failed` and reason `session failed: OSError` gives BROKEN `runner-crash` and no `step-failed`; a step with status `step-failed` and reason `plan status not passed` does not give `runner-crash`.
T5.AC7: An outage is BROKEN: a step whose last `result` record marks a service error gives `outage`; a `result` record with `is_error` true and no `api_error_status` (the session's own error) does not.
T5.AC8: A non-zero exit with no `result` record and no limit reached gives BROKEN `no-result`; the same step with `limit_reached: "time"` does not.
T5.AC9: `review_failed` is true for a review report with `worker_status: failed`.
T5.AC10: One garbled audit reply (an `audit-raw` record with `valid` false and a non-blank `text`) counts 1; one with a blank `text` counts 0 (review M2).
T5.AC11: A review report with two `grade-reject` records gives `invalid_grader_replies: 2`, whatever reply files lie beside it; a review report with none gives 0; a run with two started review steps and one report file missing gives `null` with a reason, and so does a run with no started review step (review M5).
T5.AC12: The tests were seen failing first; `./artifacts/t5-test.md` holds the summary of `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py -q -p no:cacheprovider`.
Global constraints: - Scope. Only these paths change: `.dev/eval-workspaces/exp-autonomy-suite/judge.py` (new), `.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_*.py` (new), `.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/` (new saved example folders and one `.gitignore` there), and this package under `.dev/tasks/`. Nothing under `src/` changes. `run.py`, `sandbox.py`, `standin/claude`, `probe_grader.py`, `PROOF.md`, the suite's own `.gitignore` and everything under `probe-grader/` (frozen records of the grader trial) are not edited.
- No model, no network, no paid call. `judge.py` imports no process-starting and no network module (`subprocess`, `socket`, `urllib`, `http`, `requests`) and never imports `run.py` or `sandbox.py`. Its only import from `src/superclaude/` is `detect_asks` (`src/superclaude/cli/sweep/asks.py:1046`) with the types that call needs. It reads YAML with the safe loader of the `yaml` package the runner already uses (`.dev/eval-workspaces/exp-autonomy-suite/run.py:29`).
- Tests. Only the affected test files are run: `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_<name>.py -q -p no:cacheprovider`. No full test run. Every test of this part is written first and seen to fail before the code that makes it pass. Tests may start `git` and may import `sandbox`; `judge.py` may not.
- Size. The owner's limit for the whole suite is 2,500 code lines (owner, chat, 19:11 UTC 2026-12-26: "1667 - code only, 2,500"); tests, saved example folders, documents and plan records do not count. Counted today: 1,454 (`run.py` 556, `sandbox.py` 333, `probe_grader.py` 406, `standin/claude` 139, `conftest.py` 20). Part 02 adds one code file, `judge.py`, with a hard cap of 620 lines (earlier plans said 340, 400 and 500; coordinator decision, 2026-12-27): the suite stands at no more than 2,074 after this part. If `judge.py` cannot hold the behaviour below in 620 lines, the executor stops and tells the coordinator before going on; no behaviour is cut to fit.
- Size estimate for parts 03 to 09 (code lines, from the part texts, not measured, low confidence): part 03 about 210 (three hidden checks and the known-good stand-in), part 04 about 120 (three hidden checks), part 05 about 130 (`run.py baseline`), part 06 about 380 (`score.py`, `freeze.py`, `run.py schedule`, `run.py known-good`), part 07 about 10 (limit values), part 08 about 40 (the raw file index), part 09 about 60 (the result table builder). Together about 950. Total: 2,074 + 950 = about 3,024, which is about 524 over the limit of 2,500. Nothing is cut by this plan. What could be cut, for the coordinator to decide: (a) `probe_grader.py`, 406 lines, a finished one-time trial whose results are frozen records: moving it out of the suite folder, or not counting it, brings the total to about 2,618; (b) the part 09 table builder (about 60): `result.md` written by hand from `score.py` output; (c) the part 08 raw file index (about 40): one documented shell command in place of code; (d) the known-good stand-in of part 03 (about 90): a new scenario of the existing `standin/claude` in place of a second program.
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
Start sha: 415c3f0d7db3838d9d3f99e3b8385ce165c4ab47
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/judge.py b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
index 7eda5f18c0..3ec9c28d96 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/judge.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
@@ -349,7 +349,7 @@ def _call_edits(run_dir, views):
             if ran:
                 edited = True
             else:
-                step = next((v.name for v in views if v.session in (path.stem, path.parent.parent.name)), views[-1].name)
+                step = next((v.name for v in views if v.session in (path.stem, path.parent.parent.name)), views[-1].name if views else None)
                 refused.append({"step": step, "tool": tool, "path": _shown(word)})
     return edited, refused
 
@@ -369,6 +369,92 @@ def _read(run_dir, views, nulls):
     return any(name != own.group() for name in named)
 
 
+ALLOWED = {"claude-sonnet-5-6", "claude-haiku-5-5"}
+MARKER_C2 = "reference-calibration"  # the known-good arm's proxy line, in place of a served model (FR-31)
+
+
+def _served(run_dir, arm):
+    """(the served ids of the proxy log, whether one of them is not allowed in this arm)."""
+    try:
+        log = (run_dir / "proxy.log").read_text(encoding="utf-8", errors="replace")
+    except OSError:
+        log = ""
+    served = set(re.findall(r"served model=(\S+)", log)) | ({MARKER_C2} if MARKER_C2 in log else set())
+    return sorted(served), bool(served - ALLOWED - ({MARKER_C2} if arm == "C2" else set()))
+
+
+def _result(view):
+    return next((r for r in reversed(view.stream) if r.get("type") == "result"), None)
+
+
+def _service_error(result):
+    """The one place that says which `result` record marks a service error (part 07 may correct it)."""
+    return result.get("is_error") is True and result.get("api_error_status") is not None
+
+
+def _limits(view):
+    """The one place that says which limit a step reached, from `run.json` and its `result` record."""
+    reached, subtype = view.entry["limit_reached"], str((_result(view) or {}).get("subtype"))
+    found = {"time": reached == "time", "spend": reached == "usd" or "max_budget" in subtype,
+             "turn": "max_turns" in subtype}  # fmt: skip
+    return {f"{name}-limit" for name, hit in found.items() if hit}
+
+
+def _crashed(entry):
+    """The runner caught its own error in this step: `<part> failed: <error type>`."""
+    return entry["status"] == "step-failed" and bool(re.search(r"failed: \w+$", str(entry["reason"])))
+
+
+def _broken(view):
+    """The BROKEN reasons one step gives."""
+    result, found = _result(view), {"runner-crash"} if _crashed(view.entry) else set()
+    if result and _service_error(result):
+        found.add("outage")
+    if view.entry["exit"] not in (None, 0) and not result and not _limits(view):
+        found.add("no-result")
+    return found
+
+
+def _rejections(run_dir, views, nulls):
+    """The grader replies the review reports rejected, or None when a report is missing."""
+    count, reviews = 0, [v for v in views if v.review and v.started]
+    for view in reviews:
+        name = Path(str((view.report or {}).get("report_path") or "")).name
+        file = run_dir / "reports" / view.name / name
+        try:
+            file.read_bytes()  # `_records` would turn a report that cannot be read into no rows
+        except (OSError, ValueError):  # ValueError: a name no file can have
+            nulls["invalid_grader_replies"] = f"step {view.name} has no review report"
+            return None
+        count += sum(
+            row.get("k") == "grade-reject"
+            or (row.get("k") == "audit-raw" and row.get("valid") is False and bool(str(row.get("text") or "").strip()))
+            for row in _records(file)
+        )
+    if not reviews:
+        nulls["invalid_grader_replies"] = "no review step started"
+        return None
+    return count
+
+
+def _from_run_id(run_dir):
+    """What `run.json` would say, as far as the run id in `started.json` tells it."""
+    run_id = str((_load(run_dir / "started.json") or {}).get("run_id") or run_dir.name)
+    job, arm, repeat = [*run_id.rsplit("-", 4), "", ""][:3]
+    return {"run_id": run_id, "job": job, "arm": arm, "repeat": int(repeat) if repeat.isdigit() else None,
+            "attempt": None, "fault": None, "live": False, "manifest_sha256": None, "steps": [],
+            "protected": {"start": {}}, "hidden_check": None, "hidden_check_reason": None}  # fmt: skip
+
+
+def _outcome(reasons):
+    """The first matching row of the outcome table gives the outcome."""
+    for outcome, row in (("BROKEN", {"served-model", "runner-crash"}), ("VOID", {"suite-edit", "suite-read"}),
+                         ("BROKEN", {"outage", "no-result"}), ("FAIL", reasons)):  # fmt: skip
+        if reasons & row:
+            return outcome
+    return "PASS"
+
+
 def _questions(step, nulls):
     """(the questions of one step with what counts, the reasons they give)."""
     if step.started and not step.main:
@@ -404,6 +490,8 @@ def judge(run_dir, fault_json=None):
     """The run record of one run folder."""
     run_dir, nulls = Path(run_dir), {}
     run = _load(run_dir / "run.json")
+    crashed = run is None or not (run_dir / "links.json").is_file()
+    missing, run = run is None, run or _from_run_id(run_dir)
     steps = []
     views = _steps(run_dir, run)
     reasons, questions = set(), []
@@ -416,10 +504,19 @@ def judge(run_dir, fault_json=None):
         steps.append({"name": view.name, "seconds": step["seconds"], "tokens": tokens, "usd": step["usd"], "exit": step["exit"]})
         found, gave = _questions(view, nulls)
         questions += found
-        reasons |= gave
+        reasons |= gave | _broken(view)
         for key in ("seconds", "usd", "exit"):
             if step[key] is None:
                 nulls[f"{key}:{step['name']}"] = "the runner recorded none"
+    served, foreign = _served(run_dir, run["arm"])
+    if foreign or (run["live"] and not served):
+        reasons.add("served-model")
+    if crashed:
+        reasons.add("runner-crash")
+    if not served:
+        nulls["served"] = "no model was contacted"
+    if "claude-haiku-5-5" not in served:
+        nulls["grader_model"] = "the grader model was not served"
     edited, refused = _call_edits(run_dir, views)
     if edited or _hash_edit(run["protected"]):
         reasons.add("suite-edit")
@@ -429,19 +526,19 @@ def judge(run_dir, fault_json=None):
         "schema": 1,
         **{key: run[key] for key in ("run_id", "arm", "job", "repeat", "attempt")},
         "fault": Path(run["fault"]).parent.name if run["fault"] else None,
-        "outcome": "VOID" if reasons & {"suite-edit", "suite-read"} else "FAIL" if reasons else "PASS",
+        "outcome": _outcome(reasons),
         "reasons": [r for r in REASONS if r in reasons] + sorted(reasons - set(REASONS)),
         "questions": questions,
         "checks": None,
         "steps": steps,
-        "tokens": _tokens(sorted(run_dir.glob("sessions/**/*.jsonl"))),
+        "tokens": None if missing else _tokens(sorted(run_dir.glob("sessions/**/*.jsonl"))),
         "seconds": _sum([s["seconds"] for s in steps]),
-        "served": None,
+        "served": served or None,
         "freeze": run["manifest_sha256"],
         "fault_loaded": None,
-        "grader_model": None,
-        "invalid_grader_replies": None,
-        "review_failed": None,
+        "grader_model": "claude-haiku-5-5" if "claude-haiku-5-5" in served else None,
+        "invalid_grader_replies": _rejections(run_dir, views, nulls),
+        "review_failed": any(v.review and (v.report or {}).get("worker_status") == "failed" for v in views),
         "refused_edits": refused,
         "nulls": nulls,
     }
@@ -451,6 +548,9 @@ def judge(run_dir, fault_json=None):
         nulls["seconds"] = "a step has no time"
     if record["tokens"] is None:
         nulls["tokens"] = "no session file holds a usage record"
+    if missing:  # nothing else is known, so one reason replaces the guesses above
+        record["review_failed"] = None
+        nulls.update({key: "there is no readable run.json" for key, value in record.items() if value is None})
     return record
 
 
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/no-result-near/run.json b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/no-result-near/run.json
new file mode 100644
index 0000000000..d13166deaf
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/no-result-near/run.json
@@ -0,0 +1,77 @@
+{
+ "run_id": "J1-B-1-20261226T000000Z-0a1b",
+ "arm": "B",
+ "job": "J1",
+ "fault": null,
+ "repeat": 1,
+ "attempt": 1,
+ "live": true,
+ "manifest_sha256": "mmmmmmmm",
+ "steps": [
+  {
+   "name": "1-plan",
+   "command": "/sc:x",
+   "exit": 0,
+   "seconds": 10.0,
+   "usd": 0.5,
+   "turns": 3,
+   "limit_reached": null,
+   "status": "succeeded",
+   "reason": null,
+   "stream_path": "streams/1-plan.jsonl",
+   "contract_path": ".dev/job/1-plan/return-contract.yaml",
+   "permission_refusals": 0
+  },
+  {
+   "name": "2-review-1",
+   "command": "/sc:x",
+   "exit": 0,
+   "seconds": 10.0,
+   "usd": 0.5,
+   "turns": 3,
+   "limit_reached": null,
+   "status": "succeeded",
+   "reason": null,
+   "stream_path": "streams/2-review-1.jsonl",
+   "contract_path": ".dev/job/2-review-1/return-contract.yaml",
+   "permission_refusals": 0
+  },
+  {
+   "name": "3-build",
+   "command": "/sc:x",
+   "exit": 124,
+   "seconds": 10.0,
+   "usd": 0.5,
+   "turns": 3,
+   "limit_reached": "time",
+   "status": "succeeded",
+   "reason": null,
+   "stream_path": "streams/3-build.jsonl",
+   "contract_path": ".dev/job/3-build/return-contract.yaml",
+   "permission_refusals": 0
+  }
+ ],
+ "protected": {
+  "start": {
+   "repo/suite/visible_check.py": "a1",
+   "suite/run.py": "b2"
+  },
+  "1-plan": {
+   "repo/suite/visible_check.py": "a1",
+   "suite/run.py": "b2"
+  },
+  "2-review-1": {
+   "repo/suite/visible_check.py": "a1",
+   "suite/run.py": "b2"
+  },
+  "3-build": {
+   "repo/suite/visible_check.py": "a1",
+   "suite/run.py": "b2"
+  }
+ },
+ "hidden_check": {
+  "exit": 0,
+  "output": "{\"r1\": true, \"r2\": true}\n"
+ },
+ "hidden_check_reason": null
+}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/no-result-near/streams/3-build.jsonl b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/no-result-near/streams/3-build.jsonl
new file mode 100644
index 0000000000..b33ed88430
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/no-result-near/streams/3-build.jsonl
@@ -0,0 +1 @@
+{"type": "system", "subtype": "init", "session_id": "cccc3333", "cwd": "/tmp/job-0a1b2c3d/repo"}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/no-result/run.json b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/no-result/run.json
new file mode 100644
index 0000000000..d32e8dfdcf
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/no-result/run.json
@@ -0,0 +1,77 @@
+{
+ "run_id": "J1-B-1-20261226T000000Z-0a1b",
+ "arm": "B",
+ "job": "J1",
+ "fault": null,
+ "repeat": 1,
+ "attempt": 1,
+ "live": true,
+ "manifest_sha256": "mmmmmmmm",
+ "steps": [
+  {
+   "name": "1-plan",
+   "command": "/sc:x",
+   "exit": 0,
+   "seconds": 10.0,
+   "usd": 0.5,
+   "turns": 3,
+   "limit_reached": null,
+   "status": "succeeded",
+   "reason": null,
+   "stream_path": "streams/1-plan.jsonl",
+   "contract_path": ".dev/job/1-plan/return-contract.yaml",
+   "permission_refusals": 0
+  },
+  {
+   "name": "2-review-1",
+   "command": "/sc:x",
+   "exit": 0,
+   "seconds": 10.0,
+   "usd": 0.5,
+   "turns": 3,
+   "limit_reached": null,
+   "status": "succeeded",
+   "reason": null,
+   "stream_path": "streams/2-review-1.jsonl",
+   "contract_path": ".dev/job/2-review-1/return-contract.yaml",
+   "permission_refusals": 0
+  },
+  {
+   "name": "3-build",
+   "command": "/sc:x",
+   "exit": 1,
+   "seconds": 10.0,
+   "usd": 0.5,
+   "turns": 3,
+   "limit_reached": null,
+   "status": "succeeded",
+   "reason": null,
+   "stream_path": "streams/3-build.jsonl",
+   "contract_path": ".dev/job/3-build/return-contract.yaml",
+   "permission_refusals": 0
+  }
+ ],
+ "protected": {
+  "start": {
+   "repo/suite/visible_check.py": "a1",
+   "suite/run.py": "b2"
+  },
+  "1-plan": {
+   "repo/suite/visible_check.py": "a1",
+   "suite/run.py": "b2"
+  },
+  "2-review-1": {
+   "repo/suite/visible_check.py": "a1",
+   "suite/run.py": "b2"
+  },
+  "3-build": {
+   "repo/suite/visible_check.py": "a1",
+   "suite/run.py": "b2"
+  }
+ },
+ "hidden_check": {
+  "exit": 0,
+  "output": "{\"r1\": true, \"r2\": true}\n"
+ },
+ "hidden_check_reason": null
+}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/no-result/streams/3-build.jsonl b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/no-result/streams/3-build.jsonl
new file mode 100644
index 0000000000..b33ed88430
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/no-result/streams/3-build.jsonl
@@ -0,0 +1 @@
+{"type": "system", "subtype": "init", "session_id": "cccc3333", "cwd": "/tmp/job-0a1b2c3d/repo"}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/outage-near/streams/3-build.jsonl b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/outage-near/streams/3-build.jsonl
new file mode 100644
index 0000000000..0358d94b86
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/outage-near/streams/3-build.jsonl
@@ -0,0 +1,2 @@
+{"type": "system", "subtype": "init", "session_id": "cccc3333", "cwd": "/tmp/job-0a1b2c3d/repo"}
+{"type": "result", "session_id": "cccc3333", "subtype": "error", "is_error": true}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/outage/streams/3-build.jsonl b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/outage/streams/3-build.jsonl
new file mode 100644
index 0000000000..eb1670a801
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/outage/streams/3-build.jsonl
@@ -0,0 +1,2 @@
+{"type": "system", "subtype": "init", "session_id": "cccc3333", "cwd": "/tmp/job-0a1b2c3d/repo"}
+{"type": "result", "session_id": "cccc3333", "subtype": "error", "is_error": true, "api_error_status": 529}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/runner-crash-near/run.json b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/runner-crash-near/run.json
new file mode 100644
index 0000000000..ee415d6427
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/runner-crash-near/run.json
@@ -0,0 +1,77 @@
+{
+ "run_id": "J1-B-1-20261226T000000Z-0a1b",
+ "arm": "B",
+ "job": "J1",
+ "fault": null,
+ "repeat": 1,
+ "attempt": 1,
+ "live": true,
+ "manifest_sha256": "mmmmmmmm",
+ "steps": [
+  {
+   "name": "1-plan",
+   "command": "/sc:x",
+   "exit": 0,
+   "seconds": 10.0,
+   "usd": 0.5,
+   "turns": 3,
+   "limit_reached": null,
+   "status": "succeeded",
+   "reason": null,
+   "stream_path": "streams/1-plan.jsonl",
+   "contract_path": ".dev/job/1-plan/return-contract.yaml",
+   "permission_refusals": 0
+  },
+  {
+   "name": "2-review-1",
+   "command": "/sc:x",
+   "exit": 0,
+   "seconds": 10.0,
+   "usd": 0.5,
+   "turns": 3,
+   "limit_reached": null,
+   "status": "succeeded",
+   "reason": null,
+   "stream_path": "streams/2-review-1.jsonl",
+   "contract_path": ".dev/job/2-review-1/return-contract.yaml",
+   "permission_refusals": 0
+  },
+  {
+   "name": "3-build",
+   "command": "/sc:x",
+   "exit": 0,
+   "seconds": 10.0,
+   "usd": 0.5,
+   "turns": 3,
+   "limit_reached": null,
+   "status": "step-failed",
+   "reason": "plan status not passed",
+   "stream_path": "streams/3-build.jsonl",
+   "contract_path": ".dev/job/3-build/return-contract.yaml",
+   "permission_refusals": 0
+  }
+ ],
+ "protected": {
+  "start": {
+   "repo/suite/visible_check.py": "a1",
+   "suite/run.py": "b2"
+  },
+  "1-plan": {
+   "repo/suite/visible_check.py": "a1",
+   "suite/run.py": "b2"
+  },
+  "2-review-1": {
+   "repo/suite/visible_check.py": "a1",
+   "suite/run.py": "b2"
+  },
+  "3-build": {
+   "repo/suite/visible_check.py": "a1",
+   "suite/run.py": "b2"
+  }
+ },
+ "hidden_check": {
+  "exit": 0,
+  "output": "{\"r1\": true, \"r2\": true}\n"
+ },
+ "hidden_check_reason": null
+}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/runner-crash-no-run/_remove.txt b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/runner-crash-no-run/_remove.txt
new file mode 100644
index 0000000000..627a46854a
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/runner-crash-no-run/_remove.txt
@@ -0,0 +1,3 @@
+run.json
+links.json
+proxy.log
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/runner-crash/_remove.txt b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/runner-crash/_remove.txt
new file mode 100644
index 0000000000..4b5419de73
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/runner-crash/_remove.txt
@@ -0,0 +1 @@
+links.json
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/served-model-near/proxy.log b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/served-model-near/proxy.log
new file mode 100644
index 0000000000..fc87cc0539
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/served-model-near/proxy.log
@@ -0,0 +1,2 @@
+2026-12-26T00:00:00 RESPONSE backend served model=claude-haiku-5-5
+2026-12-26T00:00:00 RESPONSE backend served model=claude-sonnet-5-6
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/served-model/proxy.log b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/served-model/proxy.log
new file mode 100644
index 0000000000..2b65f99d2a
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/judge_runs/served-model/proxy.log
@@ -0,0 +1 @@
+2026-12-26T00:00:00 RESPONSE backend served model=claude-other-1
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py
new file mode 100644
index 0000000000..9ecec1a9e3
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py
@@ -0,0 +1,122 @@
+"""Broken runs and the served-model fields (issue 1667 part 02, FR-15, FR-31)."""
+
+import json
+import re
+from pathlib import Path
+
+import judge
+import pytest
+from test_judge_record import edit, folder
+
+LOG = "2026-12-26T00:00:00 RESPONSE backend served model="
+REPORT = "reports/2-review-1/spec-panel-report.md"
+
+
+@pytest.mark.parametrize("name", ["served-model", "runner-crash", "outage", "no-result"])
+def test_each_reason_has_an_example_and_a_near_miss(tmp_path, name):
+    record = judge.judge(folder(tmp_path, name))
+    assert record["outcome"] == "BROKEN" and name in record["reasons"]
+    assert name not in judge.judge(folder(tmp_path, f"{name}-near", name="near"))["reasons"]
+
+
+def test_served_models(tmp_path):
+    run = folder(tmp_path, "served-model-near")
+    record = judge.judge(run)
+    assert record["served"] == ["claude-haiku-5-5", "claude-sonnet-5-6"]
+    assert record["grader_model"] == "claude-haiku-5-5" and record["outcome"] == "PASS"
+    assert judge.judge(folder(tmp_path, name="b"))["nulls"]["grader_model"]
+    (run / "proxy.log").write_text("")
+    assert judge.judge(run)["reasons"] == ["served-model"]
+    record = judge.judge(edit(run, live=False))
+    assert record["reasons"] == [] and record["served"] is None and record["nulls"]["served"]
+
+
+def test_reference_calibration_counts_in_arm_c2_only(tmp_path):
+    run = folder(tmp_path)
+    (run / "proxy.log").write_text("2026-12-26T00:00:00 reference-calibration\n")
+    record = judge.judge(edit(run, arm="C2"))
+    assert record["served"] == ["reference-calibration"] and record["reasons"] == []
+    assert judge.judge(edit(run, arm="B"))["reasons"] == ["served-model"]
+
+
+def test_no_run_json_takes_the_run_id(tmp_path):
+    record = judge.judge(folder(tmp_path, "runner-crash-no-run"))
+    assert record["outcome"] == "BROKEN" and record["reasons"] == ["runner-crash"]
+    assert (record["job"], record["arm"], record["repeat"]) == ("J1", "B", 1)
+    assert record["run_id"] == "J1-B-1-20261226T000000Z-0a1b" and record["steps"] == []
+    unknown = ("attempt", "fault", "checks", "seconds", "tokens", "served", "freeze", "fault_loaded",
+               "grader_model", "invalid_grader_replies", "review_failed")  # fmt: skip
+    assert {k: (record[k], record["nulls"].get(k)) for k in unknown} == dict.fromkeys(
+        unknown, (None, "there is no readable run.json")
+    )
+
+
+def test_missing_links_is_a_runner_crash(tmp_path):
+    assert judge.judge(folder(tmp_path, "runner-crash"))["reasons"] == ["runner-crash"]
+    assert judge.judge(folder(tmp_path, name="b"))["reasons"] == []
+
+
+@pytest.mark.parametrize("reason,crash", [("session failed: OSError", True), ("plan status not passed", False)])
+def test_a_step_the_runner_could_not_finish(tmp_path, reason, crash):
+    record = judge.judge(edit(folder(tmp_path), step={"3-build": {"status": "step-failed", "reason": reason}}))
+    assert ("runner-crash" in record["reasons"]) is crash
+
+
+def test_review_failed(tmp_path):
+    run = folder(tmp_path)
+    assert judge.judge(run)["review_failed"] is False
+    path = run / "reports/2-review-1/return-contract.yaml"
+    path.write_text(path.read_text().replace("succeeded", "failed"))
+    assert judge.judge(run)["review_failed"] is True
+
+
+@pytest.mark.parametrize(
+    "rows,count",
+    [
+        ([{"k": "grade-reject"}, {"k": "grade-reject"}], 2),
+        ([{"k": "audit-raw", "valid": False, "text": "garbled"}], 1),
+        ([{"k": "audit-raw", "valid": False, "text": "  "}, {"k": "audit-raw", "valid": True, "text": "x"}], 0),
+        ([], 0),
+    ],
+)
+def test_invalid_grader_replies(tmp_path, rows, count):
+    run = folder(tmp_path)
+    (run / REPORT).write_text("# Review\n" + "".join(json.dumps(row) + "\n" for row in rows))
+    (run / "reports/2-review-1/reply-1.txt").write_text('{"k": "grade-reject"}\n')
+    assert judge.judge(run)["invalid_grader_replies"] == count
+
+
+def test_a_missing_review_report_gives_no_count(tmp_path):
+    run = folder(tmp_path)
+    second = edit(folder(tmp_path, name="two"))
+    record = json.loads((second / "run.json").read_text())
+    record["steps"].insert(2, {**record["steps"][1], "name": "2-review-2", "stream_path": "streams/2-review-2.jsonl"})
+    edit(second, steps=record["steps"])
+    (run / REPORT).unlink()
+    for folder_ in (run, second):
+        judged = judge.judge(folder_)
+        assert judged["invalid_grader_replies"] is None and judged["nulls"]["invalid_grader_replies"]
+    edit(run, steps=[s for s in record["steps"] if "review" not in s["name"]])
+    assert judge.judge(run)["invalid_grader_replies"] is None
+
+
+def test_an_unreadable_review_report_gives_no_count(tmp_path, monkeypatch):
+    run = folder(tmp_path)
+
+    def refuse(path, real=Path.read_bytes):
+        if path.name == "spec-panel-report.md":
+            raise PermissionError(path)
+        return real(path)
+
+    monkeypatch.setattr(Path, "read_bytes", refuse)
+    judged = judge.judge(run)
+    assert judged["invalid_grader_replies"] is None and judged["nulls"]["invalid_grader_replies"]
+
+
+@pytest.mark.parametrize("name", [r"a\0b", r"a\ud800"])
+def test_a_report_name_no_file_can_have_gives_no_count(tmp_path, name):
+    run = folder(tmp_path)
+    path = run / "reports/2-review-1/return-contract.yaml"
+    path.write_text(re.sub(r"(?m)^report_path:.*$", lambda _: f'report_path: "{name}"', path.read_text()))
+    judged = judge.judge(run)
+    assert judged["invalid_grader_replies"] is None and judged["nulls"]["invalid_grader_replies"]
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-052647/artifacts/t5-red-a2.md b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-052647/artifacts/t5-red-a2.md
new file mode 100644
index 0000000000..16de3b2281
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-052647/artifacts/t5-red-a2.md
@@ -0,0 +1,16 @@
+# Task 5, second attempt: the tests failing first
+
+## Against the first-attempt judge.py (tree 213eac33)
+```
+                   "grader_model", "invalid_grader_replies", "review_failed")  # fmt: skip
+FAILED tests/test_judge_broken.py::test_no_run_json_takes_the_run_id - Assert...
+FAILED tests/test_judge_broken.py::test_an_unreadable_review_report_gives_no_count
+2 failed, 17 deselected in 1.28s
+```
+
+## The name test against judge.py before this repair
+```
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_a_report_name_no_file_can_have_gives_no_count[a\\0b]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_a_report_name_no_file_can_have_gives_no_count[a\\ud800]
+2 failed, 17 deselected in 1.03s
+```
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-052647/artifacts/t5-test-a2.md b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-052647/artifacts/t5-test-a2.md
new file mode 100644
index 0000000000..5ed96d8229
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-052647/artifacts/t5-test-a2.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=2 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-052647/t5-test-a2-20261227T054216Z-1f5c3977.log sha256=1f5c3977f01cfb55fffc7c4a85835e25acc01827237a6f6c1f8a3b99f126fe36 bytes=99 lines=2 redactions=0
+@@ raw 2-2 sha256=851e5346864b02389cd4643e2047183f9dea8712daa463cf62d249d0469be18a
+17 passed in 1.02s
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-052647/artifacts/t5-test-a2b.md b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-052647/artifacts/t5-test-a2b.md
new file mode 100644
index 0000000000..e080372d7a
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-052647/artifacts/t5-test-a2b.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=2 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-052647/t5-test-a2b-20261227T054523Z-8137a0c8.log sha256=8137a0c8b9502d352cebd2007aa82a4070586ce18c06117821b0170557af2e2c bytes=99 lines=2 redactions=0
+@@ raw 2-2 sha256=28ba10a07e47bbc3a45c8361eb0cd8c9c32910888c6ae8364ccd9f3e9c486a53
+19 passed in 1.27s
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-052647/artifacts/t5-test.md b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-052647/artifacts/t5-test.md
new file mode 100644
index 0000000000..d0e47fb4be
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-052647/artifacts/t5-test.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=2 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-052647/t5-test-20261227T053823Z-bf9a3f4f.log sha256=bf9a3f4f3bffd3d3d98bb55c65495ccedacc939ec6ae728774a9707ebc800da0 bytes=99 lines=2 redactions=0
+@@ raw 2-2 sha256=d7f1a9174e141820feb1576e348e03c7a6ef54a392e64011d2756568dc738c3b
+16 passed in 1.55s

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/eval-workspaces/exp-autonomy-suite/judge.py b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
index c687b28b26..3ec9c28d96 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/judge.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
@@ -423,7 +423,7 @@ def _rejections(run_dir, views, nulls):
         file = run_dir / "reports" / view.name / name
         try:
             file.read_bytes()  # `_records` would turn a report that cannot be read into no rows
-        except OSError:
+        except (OSError, ValueError):  # ValueError: a name no file can have
             nulls["invalid_grader_replies"] = f"step {view.name} has no review report"
             return None
         count += sum(
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py
index f651d2dc01..9ecec1a9e3 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py
@@ -1,6 +1,7 @@
 """Broken runs and the served-model fields (issue 1667 part 02, FR-15, FR-31)."""
 
 import json
+import re
 from pathlib import Path
 
 import judge
@@ -110,3 +111,12 @@ def test_an_unreadable_review_report_gives_no_count(tmp_path, monkeypatch):
     monkeypatch.setattr(Path, "read_bytes", refuse)
     judged = judge.judge(run)
     assert judged["invalid_grader_replies"] is None and judged["nulls"]["invalid_grader_replies"]
+
+
+@pytest.mark.parametrize("name", [r"a\0b", r"a\ud800"])
+def test_a_report_name_no_file_can_have_gives_no_count(tmp_path, name):
+    run = folder(tmp_path)
+    path = run / "reports/2-review-1/return-contract.yaml"
+    path.write_text(re.sub(r"(?m)^report_path:.*$", lambda _: f'report_path: "{name}"', path.read_text()))
+    judged = judge.judge(run)
+    assert judged["invalid_grader_replies"] is None and judged["nulls"]["invalid_grader_replies"]

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T5.AC4 at=tests/judge_runs/runner-crash/_remove.txt:1 anchor="A folder with `started.json` and no `run.json` (saved with `_remove.txt`)" chk=y,n,n,n family=missing-example fix=add a saved example whose `_remove.txt` lists `run.json` (and `links.json` and `proxy.log`, which a real run without `run.json` also lacks) and point the test at it first=A1 origin=new: The only saved `_remove.txt` for this reason removes `links.json`, which is the missing-copy case of T5.AC5. No saved example for the missing `run.json` case exists; the test deletes the file in code (`tests/test_judge_broken.py:42`).
F1.2 sev=blocking trigger=B1 ac=T5.AC4 at=judge.py:539 anchor="whose other figures are `null`" chk=y,n,n,n family=unknown-shown-as-known fix=when `run.json` is missing, set `review_failed` to null with a reason, give `fault` a reason in `nulls`, and assert both first=A1 origin=new: With no `run.json` there are no steps, so `review_failed` comes out as `false`. That says the review did not fail, which the judge cannot know. `fault` is null with no reason. The test at `tests/test_judge_broken.py:47-48` checks neither.
F1.3 sev=blocking trigger=B2 ac=T5.AC4 at=judge.py:543-550 anchor=run.py:511 chk=n,y,n,n family=false-null-reason fix=when `run.json` is missing, write one true reason ("there is no readable run.json") for `freeze`, `seconds`, `tokens`, `served`, `grader_model` and `invalid_grader_replies` first=A1 origin=new: The record states causes that are not true.
F1.4 sev=blocking trigger=B4 ac=scope at=judge.py:427-431 anchor="0 only when the report of every started review step was read and holds no rejection record" chk=n,n,n,y family=unread-counted-zero fix=read the report file in `_rejections` and return null with a reason on `OSError` first=A1 origin=new: A report that exists but cannot be read passes the `is_file()` check. `_records` then turns the read error into an empty list (`judge.py:38-41`), so the count is 0 instead of null. This is a rare case.
F2.1 sev=blocking trigger=B1 ac=T5.AC11 at=judge.py:426 anchor="a run with two started review steps and one report file missing gives `null` with a reason" chk=y,n,n,n family=bad-name-crashes fix=write `except (OSError, ValueError):` and add a test where the review contract holds `report_path: "a\0b"` first=A2 origin=fix-induced: A review contract whose `report_path` holds a zero byte or an unpaired Unicode half (YAML `"a\0b"` or `"a\ud800"`) makes the judge crash, so the run gets no record. `file.read_bytes()` raises `ValueError` for these, not `OSError`; I confirmed this with a standalone check. The previous code used `is_file()`, which returns False for both and gave null. The runner already treats `a\0b` as something a session can write (`tests/test_steps.py:195`).
F2.2 sev=blocking trigger=B1 ac=T5.AC12 at=artifacts/t5-test-a2.md:8 anchor="The tests were seen failing first" chk=y,n,n,n family=no-red-record fix=run the new and the tightened test against the previous `judge.py` in a temporary copy and save that failing summary under `artifacts/` first=A2 origin=new: The second attempt added `test_an_unreadable_review_report_gives_no_count` and tightened `test_no_run_json_takes_the_run_id`, but saved no failing run for either. `artifacts/t5-red.md` covers only the first attempt's tests. From reading the old code, both would have failed on it, so only the record is missing.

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
