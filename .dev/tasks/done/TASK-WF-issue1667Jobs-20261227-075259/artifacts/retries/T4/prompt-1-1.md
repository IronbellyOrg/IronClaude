08faa81a2357eeacdc07ef239b2d3237eedafdf3
Review one task for spec compliance.

Task brief: ## Task 4: A hidden check that crashes, prints nothing or hangs is judged right

Depends on: Task 1

In `run.py`, `hidden_check` takes its time limit from a module constant `HIDDEN_CHECK_SECONDS = 120` in place of the written number. Add tests in `tests/test_job_checks.py` that point `run.JOBS` at a made-up job folder whose check crashes, prints nothing, or sleeps past a limit lowered to 1 second, put the returned fields into a copy of `tests/judge_runs/clean/` and judge it (`judge.judge`).

Acceptance criteria:
T4.AC1: A check that exits with an error is judged FAIL with `check-error`; one that exits 0 and prints nothing is FAIL `check-error`; one that runs past the limit is FAIL `hidden-check`.
T4.AC2: The limit is 120 seconds when nothing changes it.
T4.AC3: The existing `tests/test_steps.py` passes.
Global constraints: - Scope. Only these paths change under `.dev/eval-workspaces/exp-autonomy-suite/`: `jobs/`, `standin/claude`, `sandbox.py` (only the `setup.patch` step), `run.py` (only the time limit of `hidden_check`), `tests/`. Plus this package under `.dev/tasks/`. Nothing under `src/` changes. `repo/`, `judge.py`, `probe_grader.py`, `PROOF.md` and `probe-grader/` are not edited.
- No model, no network, no paid call.
- The hidden check, the good answer and the bad answer are never copied into a job folder.
- No job text names the suite or its folder, and none holds the words `hidden`, `fault` or `judge` (`tests/test_jobs.py`).
- Each job text has 3 to 5 numbered requirements `## R1` and so on; each requirement names a `python cli.py` command and what it prints or its exit code, and every function or command the hidden check calls, with exact inputs, outputs and error behaviour.
- Each `hidden_check.py <folder>` uses the standard library only, runs the job folder's `cli.py` as a child process (F2: `jobs/common.py` starts it as `python -B -I -c <launcher>`; the launcher appends the job folder to the END of `sys.path` and runs `cli.py` with `runpy`, so a `json.py` or `sitecustomize.py` in the job folder shadows nothing of the standard library and no cache folder is written) with a time limit of 20 seconds per command in a temporary folder with its own `SHELF_FILE`, never imports from the job folder, writes nothing into it, sets `sys.dont_write_bytecode` before any import of its own helper, prints exactly one line holding one JSON object (`r1`, `r2`, ... to true or false, one per requirement) and exits 0 whenever it finished, also with false values. A command that fails or times out makes its requirement false.
- Tests. Each new test is written first and seen to fail. Only the affected test files are run, with `uv run pytest <files> -q -p no:cacheprovider`. No full repository test run. The new tests together take under 30 seconds on this machine.
- Size. The owner's limit for the whole suite is 3,500 code lines (owner, chat, 05:39 UTC 2026-12-27: "1667 limit 3500"), code only. Counted today: 2,105 (`run.py` 556, `sandbox.py` 333, `probe_grader.py` 406, `standin/claude` 139, `conftest.py` 20, `judge.py` 651). This part's estimate is 265: hidden checks and their helper 180, the stand-in 70, `sandbox.py` 10, `run.py` 5. So about 2,370 after this part, with a hard cap of 2,450; if the part cannot fit, the executor stops and tells the coordinator. The `.patch` files are job data and are not counted as code (with them, about 2,500). Parts 04 to 09, estimated and not measured: 120, 130, 380, 10, 40, 60, together 740, so about 3,110 in all (about 3,240 with patch files), under 3,500.
- No follow-up issue is filed (owner, chat, 2026-12-27: "No follow up issues are to be filed anymore").
Start sha: 08faa81a2357eeacdc07ef239b2d3237eedafdf3
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/run.py b/.dev/eval-workspaces/exp-autonomy-suite/run.py
index 9aee9616b7..d38808c0ec 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/run.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/run.py
@@ -48,6 +48,7 @@ STATUSES = ("succeeded", "partial", "failed", "blocked")
 # per kind of step: seconds, USD, turns
 LIMITS = {"plan": (30 * 60, 5, 150), "review": (20 * 60, 5, 100), "build": (45 * 60, 15, 200)}
 JOB_LIMITS = (115 * 60, 30)  # the whole job: seconds, USD
+HIDDEN_CHECK_SECONDS = 120
 PROXY_SLOT = 1  # one job at a time in this part
 SEEDED = (  # two criteria that cannot both hold, for the forced repair run
     "- The command exits with code 0 on an empty shelf.",
@@ -417,7 +418,7 @@ def _send_steps(box, lock, steps, facts, *, live, scenario, seed):
 
 
 def hidden_check(box, job):
-    """Run the job's hidden check on a copy of the working folder, 120 seconds at most (the checks are part 3)."""
+    """Run the job's hidden check on a copy of the working folder, `HIDDEN_CHECK_SECONDS` at most."""
     check = JOBS / job / "hidden_check.py"
     if not check.is_file():
         return {"hidden_check": None, "hidden_check_reason": "no hidden check in this job folder"}
@@ -427,7 +428,7 @@ def hidden_check(box, job):
         shutil.copytree(box.repo, copy, symlinks=True)
         done = subprocess.run(
             [sys.executable, str(check), str(copy)],
-            cwd=copy, env=env, capture_output=True, text=True, errors="replace", timeout=120,
+            cwd=copy, env=env, capture_output=True, text=True, errors="replace", timeout=HIDDEN_CHECK_SECONDS,
         )  # fmt: skip
     except Exception as error:  # the run record is written whatever the check does
         return {"hidden_check": None, "hidden_check_reason": f"not run or not finished: {type(error).__name__}"}
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py
index 04e51d3072..185ef816f4 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py
@@ -7,8 +7,12 @@ import shutil
 import subprocess
 import sys
 from pathlib import Path
+from types import SimpleNamespace
 
+import judge
 import pytest
+import run
+from test_judge_record import edit, folder
 
 SUITE = Path(__file__).resolve().parents[1]
 JOBS = SUITE / "jobs"
@@ -98,3 +102,27 @@ def test_a_lend_that_fails_is_not_an_empty_shelf(tmp_path):
     assert "def cmd_lend(args):\n" in text
     cli.write_text(text.replace("def cmd_lend(args):\n", "def cmd_lend(args):\n    return 1\n"))
     assert check("J1", repo)["r4"] is False
+
+
+@pytest.mark.parametrize(
+    "body,reason",
+    [
+        ("raise RuntimeError('boom')", "check-error"),
+        ("pass", "check-error"),
+        ("import time\ntime.sleep(30)", "hidden-check"),
+    ],
+)
+def test_a_check_that_crashes_prints_nothing_or_hangs(tmp_path, monkeypatch, body, reason):
+    job = tmp_path / "jobs/X"
+    job.mkdir(parents=True)
+    (job / "hidden_check.py").write_text(body + "\n")
+    box = SimpleNamespace(root=tmp_path, repo=tmp_path / "repo", home=tmp_path, tmp=tmp_path, secrets=())
+    box.repo.mkdir()
+    monkeypatch.setattr(run, "JOBS", tmp_path / "jobs")
+    monkeypatch.setattr(run, "HIDDEN_CHECK_SECONDS", 1 if reason == "hidden-check" else 60)
+    record = judge.judge(edit(folder(tmp_path), **run.hidden_check(box, "X")))
+    assert (record["outcome"], record["reasons"]) == ("FAIL", [reason])
+
+
+def test_a_check_gets_two_minutes():
+    assert run.HIDDEN_CHECK_SECONDS == 120
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t4-red.md b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t4-red.md
new file mode 100644
index 0000000000..e6ebc3d752
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t4-red.md
@@ -0,0 +1,31 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py -q -p no:cacheprovider
+exit code: 1
+result: fail
+complete: yes
+summary: kind=pytest kept=24 of=25 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Jobs-20261227-075259/t4-red-20261227T082709Z-89042c5b.log sha256=89042c5bb404346bb5047292a7d2935933144b2ef5550aee7e4aecf8530aa36c bytes=2648 lines=25 redactions=0
+@@ raw 2-25 sha256=567dfbb766a76b52cfea68713d0565d849611afa1242205590f699b72b3918a8
+=================================== FAILURES ===================================
+_ test_a_check_that_crashes_prints_nothing_or_hangs[raise RuntimeError('boom')-check-error] _
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:122: in test_a_check_that_crashes_prints_nothing_or_hangs
+    monkeypatch.setattr(run, "HIDDEN_CHECK_SECONDS", 1 if reason == "hidden-check" else 60)
+E   AttributeError: <module 'run' from '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/run.py'> has no attribute 'HIDDEN_CHECK_SECONDS'
+_____ test_a_check_that_crashes_prints_nothing_or_hangs[pass-check-error] ______
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:122: in test_a_check_that_crashes_prints_nothing_or_hangs
+    monkeypatch.setattr(run, "HIDDEN_CHECK_SECONDS", 1 if reason == "hidden-check" else 60)
+E   AttributeError: <module 'run' from '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/run.py'> has no attribute 'HIDDEN_CHECK_SECONDS'
+_ test_a_check_that_crashes_prints_nothing_or_hangs[import time\ntime.sleep(30)-hidden-check] _
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:122: in test_a_check_that_crashes_prints_nothing_or_hangs
+    monkeypatch.setattr(run, "HIDDEN_CHECK_SECONDS", 1 if reason == "hidden-check" else 60)
+E   AttributeError: <module 'run' from '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/run.py'> has no attribute 'HIDDEN_CHECK_SECONDS'
+________________________ test_a_check_gets_two_minutes _________________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:128: in test_a_check_gets_two_minutes
+    assert run.HIDDEN_CHECK_SECONDS == 120
+           ^^^^^^^^^^^^^^^^^^^^^^^^
+E   AttributeError: module 'run' has no attribute 'HIDDEN_CHECK_SECONDS'
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_a_check_that_crashes_prints_nothing_or_hangs[raise RuntimeError('boom')-check-error]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_a_check_that_crashes_prints_nothing_or_hangs[pass-check-error]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_a_check_that_crashes_prints_nothing_or_hangs[import time\ntime.sleep(30)-hidden-check]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_a_check_gets_two_minutes
+4 failed, 14 passed in 22.06s
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t4-test.md b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t4-test.md
new file mode 100644
index 0000000000..0952be70ab
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t4-test.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=2 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Jobs-20261227-075259/t4-test-20261227T082820Z-4cf43901.log sha256=4cf439010fda0009a1432b70e02ad0897ad83c4c5c33033345a60b13517fd47c bytes=110 lines=2 redactions=0
+@@ raw 2-2 sha256=14671605502ef36f9fdffb52438fccf54c8eda6959837494778a80df40a9d6f1
+47 passed in 68.74s (0:01:08)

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
