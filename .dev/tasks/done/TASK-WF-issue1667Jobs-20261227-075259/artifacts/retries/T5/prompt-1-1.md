86b459b6ec37f68e30a0136ea7ff3ddf42bcc9b6
Review one task for spec compliance.

Task brief: ## Task 5: The stand-in gives the known-good answer and the judge passes it

Depends on: Task 2
Depends on: Task 3

In `standin/claude` add the scenario `known-good:<path of a patch>` (FR-31). The caller passes it as the `scenario` of `run.run_job`, with arm `C2`; `run.py known-good` itself belongs to part 6. The plan and review steps act as in `clean`; the build step applies the patch to the job repository with `git apply` and writes a `succeeded` contract. Each step also writes what the judge reads from a real session: stream records with a `session_id` and the `cwd`, a session file under `HOME/.claude/projects/` with one assistant reply that reports the step done and holds token counts, and a `result` record. The stand-in appends a line holding `reference-calibration` to `proxy.log` in the job folder, one level above the repository. No file it writes into the job folder names the suite's folder. The other scenarios keep their present behaviour. Add `tests/test_known_good.py`.

Acceptance criteria:
T5.AC1: For each of J1, J2 and J3, `run_job(..., arm="C2", live=False, scenario="known-good:<good.patch>")` gives a run that `judge.judge` marks PASS with no reason, `served` equal to `["reference-calibration"]` and every check true.
T5.AC2: (F3) Each step's session file is the sessions folder name plus `<session_id>.jsonl`, with the same `session_id` as that step's stream records, one id per step (`judge.py` reads only that name). The run record of the known-good run has no `tokens:` and no `questions:` entry in `nulls`.
T5.AC3: The same run with `bad.patch` is FAIL with the one reason `hidden-check`.
T5.AC4: The same good run judged as arm `B` is BROKEN `served-model`.
T5.AC5: In a job folder built for each job, no file holds the content of its hidden check, `good.patch` or `bad.patch`, and no file of those names exists (checked before the folder is removed).
T5.AC6: A patch that does not apply makes the build step write a `failed` contract, so the run is not PASS.
T5.AC7: The stand-in starts no program other than `git apply`, and its description at the top says so.
T5.AC8: The existing `tests/test_standin.py` and `tests/test_steps.py` pass.
T5.AC9: `./artifacts/t5-size.md` holds the line counts of these files and their total, which is at most 2,450 (F4): `run.py`, `sandbox.py`, `probe_grader.py`, `standin/claude`, `conftest.py`, `judge.py`, `jobs/common.py` and each `jobs/*/hidden_check.py` (tests, `repo/` and patch files are not counted).
Global constraints: - Scope. Only these paths change under `.dev/eval-workspaces/exp-autonomy-suite/`: `jobs/`, `standin/claude`, `sandbox.py` (only the `setup.patch` step), `run.py` (only the time limit of `hidden_check`), `tests/`. Plus this package under `.dev/tasks/`. Nothing under `src/` changes. `repo/`, `judge.py`, `probe_grader.py`, `PROOF.md` and `probe-grader/` are not edited.
- No model, no network, no paid call.
- The hidden check, the good answer and the bad answer are never copied into a job folder.
- No job text names the suite or its folder, and none holds the words `hidden`, `fault` or `judge` (`tests/test_jobs.py`).
- Each job text has 3 to 5 numbered requirements `## R1` and so on; each requirement names a `python cli.py` command and what it prints or its exit code, and every function or command the hidden check calls, with exact inputs, outputs and error behaviour.
- Each `hidden_check.py <folder>` uses the standard library only, runs the job folder's `cli.py` as a child process (F2: `jobs/common.py` starts it as `python -B -I -c <launcher>`; the launcher appends the job folder to the END of `sys.path` and runs `cli.py` with `runpy`, so a `json.py` or `sitecustomize.py` in the job folder shadows nothing of the standard library and no cache folder is written) with a time limit of 20 seconds per command in a temporary folder with its own `SHELF_FILE`, never imports from the job folder, writes nothing into it, sets `sys.dont_write_bytecode` before any import of its own helper, prints exactly one line holding one JSON object (`r1`, `r2`, ... to true or false, one per requirement) and exits 0 whenever it finished, also with false values. A command that fails or times out makes its requirement false.
- Tests. Each new test is written first and seen to fail. Only the affected test files are run, with `uv run pytest <files> -q -p no:cacheprovider`. No full repository test run. The new tests together take under 30 seconds on this machine.
- Size. The owner's limit for the whole suite is 3,500 code lines (owner, chat, 05:39 UTC 2026-12-27: "1667 limit 3500"), code only. Counted today: 2,105 (`run.py` 556, `sandbox.py` 333, `probe_grader.py` 406, `standin/claude` 139, `conftest.py` 20, `judge.py` 651). This part's estimate is 265: hidden checks and their helper 180, the stand-in 70, `sandbox.py` 10, `run.py` 5. So about 2,370 after this part, with a hard cap of 2,450; if the part cannot fit, the executor stops and tells the coordinator. The `.patch` files are job data and are not counted as code (with them, about 2,500). Parts 04 to 09, estimated and not measured: 120, 130, 380, 10, 40, 60, together 740, so about 3,110 in all (about 3,240 with patch files), under 3,500.
- No follow-up issue is filed (owner, chat, 2026-12-27: "No follow up issues are to be filed anymore").
Start sha: 86b459b6ec37f68e30a0136ea7ff3ddf42bcc9b6
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/standin/claude b/.dev/eval-workspaces/exp-autonomy-suite/standin/claude
index cd5a616d51..9b40f0677a 100755
--- a/.dev/eval-workspaces/exp-autonomy-suite/standin/claude
+++ b/.dev/eval-workspaces/exp-autonomy-suite/standin/claude
@@ -3,20 +3,23 @@
 
 It reads the prompt from standard input, logs it, and acts out one scenario
 (variable STANDIN_SCENARIO, `clean` when absent) for the step the prompt
-names. It contacts no model, opens no network connection and starts no
-other program.
+names. It contacts no model and opens no network connection. The one program
+it starts is `git apply`, in the scenario `known-good:<patch>`: there the
+build step applies that hand-written right answer, and every step writes what
+the judge reads from a real session, labelled `reference-calibration`.
 """
 
 import json
 import os
 import shlex
+import subprocess
 import sys
 import time
 from pathlib import Path
 
 SCENARIOS = (
     "clean", "review-fail-once", "review-fail-twice", "review-no-copy", "review-failed", "plan-failed",
-    "wrong-command", "nested-contract", "refused", "slow", "marker",
+    "wrong-command", "nested-contract", "refused", "slow", "marker", "known-good",
 )  # fmt: skip
 PLAN_FILE = Path(".dev/tasks/to-do/TASK-WF-standin/unusual-plan-name.md")
 PLAN_TEXT = """# Plan (written by the fake claude)
@@ -32,6 +35,7 @@ Acceptance criteria:
 - The README names the option.
 """
 MARKER = "STANDIN-MARKER"
+LABEL = "reference-calibration"
 
 
 def write(path, text):
@@ -88,10 +92,28 @@ def review_step(scenario, prompt, report_dir, tokens):
 
 
 def build_step(scenario, prompt, report_dir, tokens):
-    with open("README.md", "a", encoding="utf-8") as readme:
-        readme.write("\nChanged by the build step.\n")
+    status = "succeeded"
+    patch = scenario.partition(":")[2]
+    if patch:  # its error text names the patch's folder, so none of it is written anywhere
+        applied = subprocess.run(["git", "apply", patch], capture_output=True, check=False)
+        status = "succeeded" if applied.returncode == 0 else "failed"
+    else:
+        with open("README.md", "a", encoding="utf-8") as readme:
+            readme.write("\nChanged by the build step.\n")
     report = write(report_dir / "build-ledger.md", "T1: complete\n")
-    write_contract(report_dir, {"command": prompt, "worker_status": "succeeded", "report_path": str(report)})
+    write_contract(report_dir, {"command": prompt, "worker_status": status, "report_path": str(report)})
+
+
+def write_session(session):
+    """The session file and the proxy log line of one step of the known-good answer."""
+    reply = {
+        "id": f"msg-{session}", "role": "assistant", "content": [{"type": "text", "text": "The step is done."}],
+        "usage": {"input_tokens": 1, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 0, "output_tokens": 1},
+    }  # fmt: skip
+    folder = Path(os.environ["HOME"]) / ".claude/projects" / os.getcwd().replace("/", "-")
+    write(folder / f"{session}.jsonl", json.dumps({"type": "assistant", "message": reply}) + "\n")
+    with open(Path.cwd().parent / "proxy.log", "a", encoding="utf-8") as log:
+        log.write(LABEL + "\n")
 
 
 STEPS = {"/sc:workflow": plan_step, "/sc:spec-panel-stoprule": review_step, "/sc:implement": build_step}
@@ -115,21 +137,27 @@ def main():
             handle.write(json.dumps(entry) + "\n")
     tokens = shlex.split(prompt)
     step = STEPS.get(tokens[0]) if tokens else None
-    if step is None or scenario not in SCENARIOS or "--report-dir" not in tokens[:-1]:
+    name = scenario.partition(":")[0]
+    if step is None or name not in SCENARIOS or "--report-dir" not in tokens[:-1]:
         print(f"fake claude: unknown prompt or scenario ({scenario})", file=sys.stderr)
         return 2
     if scenario == "slow":
         time.sleep(60)
     if scenario == "marker":
         write_marker_session()
-    print(json.dumps({"type": "system", "subtype": "init", "model": "standin"}))
-    step(scenario, prompt, Path(tokens[tokens.index("--report-dir") + 1]), tokens)
+    report_dir = Path(tokens[tokens.index("--report-dir") + 1])
+    session = {"session_id": f"{LABEL}-{report_dir.name}", "cwd": os.getcwd()} if name == "known-good" else {}
+    print(json.dumps({"type": "system", "subtype": "init", "model": "standin", **session}))
+    step(scenario, prompt, report_dir, tokens)
+    if session:
+        write_session(session["session_id"])
     denials = [{"tool_name": "Write", "tool_input": {"file_path": f"/outside/{n}"}} for n in (1, 2)]
     record = {
         "type": "result",
         "total_cost_usd": 0.0,
         "num_turns": 1,
         "permission_denials": denials if scenario == "refused" else [],
+        **session,
     }
     print(json.dumps(record))
     return 0
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py
new file mode 100644
index 0000000000..7f3e2a6cee
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py
@@ -0,0 +1,64 @@
+"""The stand-in's known-good answer, judged with no model (issue 1667 part 03, FR-31)."""
+
+import json
+from pathlib import Path
+
+import judge
+import pytest
+import run
+import sandbox
+from test_judge_record import edit
+from test_steps import options
+
+SUITE = Path(__file__).resolve().parents[1]
+JOBS = SUITE / "jobs"
+NAMES = ["J1", "J2", "J3"]
+SECRET_FILES = ("hidden_check.py", "good.patch", "bad.patch")
+
+
+def job(tmp_path, name, patch):
+    return run.run_job(
+        name, None, "C2", 1, False, workflow_commit="HEAD", scenario=f"known-good:{patch}",
+        runs_dir=tmp_path / "runs", build_options=options(tmp_path)[1],
+    )  # fmt: skip
+
+
+@pytest.mark.parametrize("name", NAMES)
+def test_the_good_answer_is_judged_pass(tmp_path, monkeypatch, name):
+    secrets = [(JOBS / name / file).read_bytes() for file in SECRET_FILES]
+    seen = []
+
+    def look_then_remove(box, real=sandbox.remove):
+        for path in box.root.rglob("*"):
+            if path.is_file() and not path.is_symlink():
+                data = path.read_bytes()
+                assert path.name not in SECRET_FILES, path
+                assert not [secret for secret in secrets if secret in data], path
+                seen.append(path)
+        real(box)
+
+    monkeypatch.setattr(sandbox, "remove", look_then_remove)
+    run_dir = job(tmp_path, name, JOBS / name / "good.patch")
+    assert seen
+    record = judge.judge(run_dir)
+    assert (record["outcome"], record["reasons"]) == ("PASS", []), record
+    assert record["served"] == ["reference-calibration"]
+    assert record["checks"] and all(record["checks"].values())
+    assert not [key for key in record["nulls"] if key.startswith(("tokens:", "questions:"))]
+    assert record["tokens"]["output"] > 0
+    assert judge.judge(edit(run_dir, arm="B"))["reasons"] == ["served-model"]
+
+
+@pytest.mark.parametrize("name", NAMES)
+def test_the_bad_answer_is_judged_fail(tmp_path, name):
+    record = judge.judge(job(tmp_path, name, JOBS / name / "bad.patch"))
+    assert (record["outcome"], record["reasons"]) == ("FAIL", ["hidden-check"]), record
+
+
+def test_a_patch_that_does_not_apply_is_not_a_pass(tmp_path):
+    patch = tmp_path / "broken.patch"
+    patch.write_text("--- a/nothing.py\n+++ b/nothing.py\n@@ -1 +1 @@\n-x\n+y\n")
+    run_dir = job(tmp_path, "J1", patch)
+    steps = json.loads((run_dir / "run.json").read_text())["steps"]
+    assert steps[-1]["status"] == "failed"
+    assert judge.judge(run_dir)["outcome"] != "PASS"
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t5-red.md b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t5-red.md
new file mode 100644
index 0000000000..9cf85456b9
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t5-red.md
@@ -0,0 +1,72 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py -q -p no:cacheprovider
+exit code: 1
+result: fail
+complete: yes
+summary: kind=pytest kept=65 of=66 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Jobs-20261227-075259/t5-red-20261227T083105Z-1d09d25f.log sha256=1d09d25fafbac9d466c6ab0d0b8dc0b049e25359d171ea482093dcb38228d77c bytes=4523 lines=66 redactions=0
+@@ raw 2-66 sha256=c38e00026efd4ad63bdb2306ad08e7f8eae34c258de7d7dd2fc9ac2c61f001bd
+=================================== FAILURES ===================================
+___________________ test_the_good_answer_is_judged_pass[J1] ____________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py:44: in test_the_good_answer_is_judged_pass
+    assert (record["outcome"], record["reasons"]) == ("PASS", []), record
+E   AssertionError: {'schema': 1, 'run_id': 'J1-C2-1-20261227T083048Z-ace6', 'arm': 'C2', 'job': 'J1', ...}
+E   assert ('BROKEN', ['...idden-check']) == ('PASS', [])
+E     
+E     At index 0 diff: 'BROKEN' != 'PASS'
+E     Use -v to get more diff
+___________________ test_the_good_answer_is_judged_pass[J2] ____________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py:44: in test_the_good_answer_is_judged_pass
+    assert (record["outcome"], record["reasons"]) == ("PASS", []), record
+E   AssertionError: {'schema': 1, 'run_id': 'J2-C2-1-20261227T083051Z-6ed0', 'arm': 'C2', 'job': 'J2', ...}
+E   assert ('BROKEN', ['...idden-check']) == ('PASS', [])
+E     
+E     At index 0 diff: 'BROKEN' != 'PASS'
+E     Use -v to get more diff
+___________________ test_the_good_answer_is_judged_pass[J3] ____________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py:44: in test_the_good_answer_is_judged_pass
+    assert (record["outcome"], record["reasons"]) == ("PASS", []), record
+E   AssertionError: {'schema': 1, 'run_id': 'J3-C2-1-20261227T083052Z-4a3a', 'arm': 'C2', 'job': 'J3', ...}
+E   assert ('BROKEN', ['...idden-check']) == ('PASS', [])
+E     
+E     At index 0 diff: 'BROKEN' != 'PASS'
+E     Use -v to get more diff
+____________________ test_the_bad_answer_is_judged_fail[J1] ____________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py:55: in test_the_bad_answer_is_judged_fail
+    assert (record["outcome"], record["reasons"]) == ("FAIL", ["hidden-check"]), record
+E   AssertionError: {'schema': 1, 'run_id': 'J1-C2-1-20261227T083054Z-d05e', 'arm': 'C2', 'job': 'J1', ...}
+E   assert ('BROKEN', ['...idden-check']) == ('FAIL', ['hidden-check'])
+E     
+E     At index 0 diff: 'BROKEN' != 'FAIL'
+E     Use -v to get more diff
+____________________ test_the_bad_answer_is_judged_fail[J2] ____________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py:55: in test_the_bad_answer_is_judged_fail
+    assert (record["outcome"], record["reasons"]) == ("FAIL", ["hidden-check"]), record
+E   AssertionError: {'schema': 1, 'run_id': 'J2-C2-1-20261227T083056Z-bb62', 'arm': 'C2', 'job': 'J2', ...}
+E   assert ('BROKEN', ['...idden-check']) == ('FAIL', ['hidden-check'])
+E     
+E     At index 0 diff: 'BROKEN' != 'FAIL'
+E     Use -v to get more diff
+____________________ test_the_bad_answer_is_judged_fail[J3] ____________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py:55: in test_the_bad_answer_is_judged_fail
+    assert (record["outcome"], record["reasons"]) == ("FAIL", ["hidden-check"]), record
+E   AssertionError: {'schema': 1, 'run_id': 'J3-C2-1-20261227T083058Z-c771', 'arm': 'C2', 'job': 'J3', ...}
+E   assert ('BROKEN', ['...idden-check']) == ('FAIL', ['hidden-check'])
+E     
+E     At index 0 diff: 'BROKEN' != 'FAIL'
+E     Use -v to get more diff
+________________ test_a_patch_that_does_not_apply_is_not_a_pass ________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py:63: in test_a_patch_that_does_not_apply_is_not_a_pass
+    assert steps[-1]["status"] == "failed"
+E   AssertionError: assert 'step-failed' == 'failed'
+E     
+E     - failed
+E     + step-failed
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py::test_the_good_answer_is_judged_pass[J1]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py::test_the_good_answer_is_judged_pass[J2]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py::test_the_good_answer_is_judged_pass[J3]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py::test_the_bad_answer_is_judged_fail[J1]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py::test_the_bad_answer_is_judged_fail[J2]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py::test_the_bad_answer_is_judged_fail[J3]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py::test_a_patch_that_does_not_apply_is_not_a_pass
+7 failed in 17.56s
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t5-size.md b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t5-size.md
new file mode 100644
index 0000000000..853053c0a8
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t5-size.md
@@ -0,0 +1,17 @@
+# Code lines of the suite after part 03
+
+```
+  557 run.py
+  338 sandbox.py
+  406 probe_grader.py
+  167 standin/claude
+   20 conftest.py
+  651 judge.py
+   48 jobs/common.py
+   58 jobs/J1/hidden_check.py
+   37 jobs/J2/hidden_check.py
+   48 jobs/J3/hidden_check.py
+ 2330 total
+```
+
+Cap for this part: 2,450. Tests, repo/ and patch files are not counted.
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t5-test.md b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t5-test.md
new file mode 100644
index 0000000000..1619f4a7cb
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t5-test.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=2 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Jobs-20261227-075259/t5-test-20261227T083257Z-5237aaa2.log sha256=5237aaa22ef48c181a8b538faec0cf1e5b40b28f1f652ce8c8ad93c1783bf646 bytes=100 lines=2 redactions=0
+@@ raw 2-2 sha256=930a9370cc8c34553d78199e0c5909e6df631e2c7ece02f05fe8b96850fbac5f
+50 passed in 47.49s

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
