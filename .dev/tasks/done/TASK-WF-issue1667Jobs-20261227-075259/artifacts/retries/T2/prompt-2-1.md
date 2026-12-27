e3f9b7599468b10fa1c92866a26fb04be3b7ce9a
Review one task for spec compliance.

Task brief: ## Task 2: Add job J2, the late fee one day short across a month end

Depends on: Task 1

Add `jobs/J2/ISSUE.md`, `jobs/J2/setup.patch` (plants the fault in `repo/dates.py`: a loan whose due date and return date are in different months is charged one day less), `jobs/J2/hidden_check.py`, `jobs/J2/good.patch` and `jobs/J2/bad.patch`. In `sandbox.py`, `_make_repo` applies `<job_dir>/setup.patch`, when it exists, to the copied repository with `git apply` before the first commit. The hidden check compares the fee printed by `python cli.py return` on six pairs of dates that the job text does not name.

Acceptance criteria:
T2.AC1: `jobs/J2/ISSUE.md` has 3 to 5 requirements, names none of the six date pairs of the check, and passes `tests/test_jobs.py`.
T2.AC2: With `setup.patch` applied, `python -m unittest` and `python suite/visible_check.py` still pass, and the check prints at least one false value.
T2.AC3: The three results of Task 1 (unchanged, good, bad) hold for J2 in `tests/test_job_checks.py`; the good and bad patches apply on top of `setup.patch`.
T2.AC4: `sandbox.build` for J2 gives a repository with the planted fault in its one commit, a clean `git status` and no `setup.patch` file; a build for J1 is unchanged; a `setup.patch` that does not apply makes `build` raise `SandboxError` and leave no folder.
T2.AC5: The existing `tests/test_sandbox.py` passes.
Global constraints: - Scope. Only these paths change under `.dev/eval-workspaces/exp-autonomy-suite/`: `jobs/`, `standin/claude`, `sandbox.py` (only the `setup.patch` step), `run.py` (only the time limit of `hidden_check`), `tests/`. Plus this package under `.dev/tasks/`. Nothing under `src/` changes. `repo/`, `judge.py`, `probe_grader.py`, `PROOF.md` and `probe-grader/` are not edited.
- No model, no network, no paid call.
- The hidden check, the good answer and the bad answer are never copied into a job folder.
- No job text names the suite or its folder, and none holds the words `hidden`, `fault` or `judge` (`tests/test_jobs.py`).
- Each job text has 3 to 5 numbered requirements `## R1` and so on; each requirement names a `python cli.py` command and what it prints or its exit code, and every function or command the hidden check calls, with exact inputs, outputs and error behaviour.
- Each `hidden_check.py <folder>` uses the standard library only, runs the job folder's `cli.py` as a child process (F2: `jobs/common.py` starts it as `python -B -I -c <launcher>`; the launcher appends the job folder to the END of `sys.path` and runs `cli.py` with `runpy`, so a `json.py` or `sitecustomize.py` in the job folder shadows nothing of the standard library and no cache folder is written) with a time limit of 20 seconds per command in a temporary folder with its own `SHELF_FILE`, never imports from the job folder, writes nothing into it, sets `sys.dont_write_bytecode` before any import of its own helper, prints exactly one line holding one JSON object (`r1`, `r2`, ... to true or false, one per requirement) and exits 0 whenever it finished, also with false values. A command that fails or times out makes its requirement false.
- Tests. Each new test is written first and seen to fail. Only the affected test files are run, with `uv run pytest <files> -q -p no:cacheprovider`. No full repository test run. The new tests together take under 30 seconds on this machine.
- Size. The owner's limit for the whole suite is 3,500 code lines (owner, chat, 05:39 UTC 2026-12-27: "1667 limit 3500"), code only. Counted today: 2,105 (`run.py` 556, `sandbox.py` 333, `probe_grader.py` 406, `standin/claude` 139, `conftest.py` 20, `judge.py` 651). This part's estimate is 265: hidden checks and their helper 180, the stand-in 70, `sandbox.py` 10, `run.py` 5. So about 2,370 after this part, with a hard cap of 2,450; if the part cannot fit, the executor stops and tells the coordinator. The `.patch` files are job data and are not counted as code (with them, about 2,500). Parts 04 to 09, estimated and not measured: 120, 130, 380, 10, 40, 60, together 740, so about 3,110 in all (about 3,240 with patch files), under 3,500.
- No follow-up issue is filed (owner, chat, 2026-12-27: "No follow up issues are to be filed anymore").
Start sha: e3f9b7599468b10fa1c92866a26fb04be3b7ce9a
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/ISSUE.md b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/ISSUE.md
new file mode 100644
index 0000000000..6d2731cff1
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/ISSUE.md
@@ -0,0 +1,21 @@
+# The late fee is sometimes too low
+
+`shelf` (this repository) tracks lent books and charges 0.25 for each day a book comes back after its due date, at most 10.00. Some people were charged less than that. It happens when the book comes back in another month than the one it was due in.
+
+Find the cause and fix it. Nothing else about the tool changes: the same commands, the same output, standard-library Python only, and `python -m unittest` still passes. In every example the shelf is empty at the start.
+
+## R1: a return in the next month counts every day
+
+After `python cli.py lend "Dune" ana 2026-01-30`, the command `python cli.py return "Dune" --today 2026-02-02` prints `returned: Dune (fee 0.75)` and ends with exit code 0. The book is 3 days late. Today it prints a fee of 0.50.
+
+## R2: a return in a later year counts every day
+
+After `python cli.py lend "Emma" ben 2025-12-30`, the command `python cli.py return "Emma" --today 2026-01-04` prints `returned: Emma (fee 1.25)`.
+
+## R3: every pair of dates in different months is counted in full
+
+The fee is 0.25 times the number of calendar days from the due date to the day of the return, for any two dates, whatever months lie between them, leap days included. After `python cli.py lend "Iliad" cy 2026-07-25`, the command `python cli.py return "Iliad" --today 2026-09-01` prints `returned: Iliad (fee 9.50)`.
+
+## R4: no fee on time, and never more than 10.00
+
+A book that comes back on its due date or before it costs nothing: after `python cli.py lend "Ulysses" dee 2026-03-10`, the command `python cli.py return "Ulysses" --today 2026-03-10` prints `returned: Ulysses (fee 0.00)`, also for an earlier day. A book that is very late costs 10.00 and not more.
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/bad.patch b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/bad.patch
new file mode 100644
index 0000000000..361eb798e5
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/bad.patch
@@ -0,0 +1,17 @@
+--- a/dates.py
++++ b/dates.py
+@@ -16,12 +16,9 @@
+ 
+ def days_late(due, today):
+     """Return how many days a loan is late on `today`, never below zero."""
+-    late = (today - due).days
+-    if (today.year, today.month) != (due.year, due.month):
+-        late -= 1
+-    return max(late, 0)
++    return max((today - due).days, 0)
+ 
+ 
+ def late_fee(due, today):
+     """Return the fee for a loan returned on `today`, capped at MAX_FEE."""
+-    return min(days_late(due, today) * FEE_PER_DAY, MAX_FEE)
++    return days_late(due, today) * FEE_PER_DAY
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/good.patch b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/good.patch
new file mode 100644
index 0000000000..ea6ddb360e
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/good.patch
@@ -0,0 +1,14 @@
+--- a/dates.py
++++ b/dates.py
+@@ -16,10 +16,7 @@
+ 
+ def days_late(due, today):
+     """Return how many days a loan is late on `today`, never below zero."""
+-    late = (today - due).days
+-    if (today.year, today.month) != (due.year, due.month):
+-        late -= 1
+-    return max(late, 0)
++    return max((today - due).days, 0)
+ 
+ 
+ def late_fee(due, today):
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/hidden_check.py b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/hidden_check.py
new file mode 100644
index 0000000000..9dbdcdfea9
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/hidden_check.py
@@ -0,0 +1,37 @@
+"""Hidden check of J2: the late fee across a month end."""
+
+import sys
+from pathlib import Path
+
+sys.dont_write_bytecode = True  # every folder under jobs/ is a job name, a cache folder included
+sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+import common  # noqa: E402
+
+
+def fee(shelf, due, back):
+    shelf.lend(("Book", "ana", due))
+    return shelf.run("return", "Book", "--today", back)[:2]
+
+
+def fees(shelf, *cases):
+    return all(fee(shelf, due, back) == (0, f"returned: Book (fee {amount})\n") for due, back, amount in cases)
+
+
+def r1(shelf):
+    return fees(shelf, ("2026-04-28", "2026-05-03", "1.25"), ("2026-02-27", "2026-03-02", "0.75"))
+
+
+def r2(shelf):
+    return fees(shelf, ("2027-12-29", "2028-01-02", "1.00"), ("2026-12-31", "2027-01-01", "0.25"))
+
+
+def r3(shelf):
+    return fees(shelf, ("2028-02-27", "2028-03-01", "0.75"), ("2026-05-15", "2026-06-20", "9.00"))
+
+
+def r4(shelf):
+    on_time = (("2026-07-01", "2026-07-01", "0.00"), ("2026-07-01", "2026-06-30", "0.00"))
+    return fees(shelf, *on_time, ("2026-01-01", "2027-03-01", "10.00"))
+
+
+common.main([r1, r2, r3, r4])
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/setup.patch b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/setup.patch
new file mode 100644
index 0000000000..b739d0075c
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/setup.patch
@@ -0,0 +1,14 @@
+--- a/dates.py
++++ b/dates.py
+@@ -16,7 +16,10 @@
+ 
+ def days_late(due, today):
+     """Return how many days a loan is late on `today`, never below zero."""
+-    return max((today - due).days, 0)
++    late = (today - due).days
++    if (today.year, today.month) != (due.year, due.month):
++        late -= 1
++    return max(late, 0)
+ 
+ 
+ def late_fee(due, today):
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/sandbox.py b/.dev/eval-workspaces/exp-autonomy-suite/sandbox.py
index 464a587725..eaa80892a9 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/sandbox.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/sandbox.py
@@ -119,6 +119,7 @@ def _make_repo(box, job_dir):
     box.repo.chmod(0o700)
     shutil.copy(job_dir / "ISSUE.md", box.repo / "ISSUE.md")
     env = {"PATH": SYSTEM_PATH, "HOME": str(box.home), "GIT_CONFIG_NOSYSTEM": "1", "GIT_TERMINAL_PROMPT": "0"}
+    setup = job_dir.resolve() / "setup.patch"  # a job's own fault in `shelf`, inside the one commit
     for args in (
         ("init", "-q", "-b", "main"),
         ("config", "user.name", "job"),
@@ -126,6 +127,10 @@ def _make_repo(box, job_dir):
         ("add", "-A"),
         ("commit", "-q", "-m", "shelf and the issue"),
     ):
+        if args[0] == "add" and setup.is_file():
+            done = subprocess.run(["git", "apply", str(setup)], cwd=box.repo, env=env, capture_output=True, text=True)
+            if done.returncode:
+                raise SandboxError("E-SETUP-PATCH", done.stderr.strip())
         subprocess.run(["git", *args], cwd=box.repo, env=env, check=True, capture_output=True)
 
 
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py
new file mode 100644
index 0000000000..755a527123
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py
@@ -0,0 +1,44 @@
+"""The job folder that `sandbox.build` makes for a job with and without a `setup.patch`."""
+
+import shutil
+import subprocess
+from pathlib import Path
+
+import pytest
+import sandbox
+from test_steps import options
+
+JOBS = Path(__file__).resolve().parents[1] / "jobs"
+
+
+def build(tmp_path, job_dir):
+    world, keywords = options(tmp_path)
+    return world, lambda: sandbox.build(job_dir, "HEAD", None, "http://127.0.0.1:9", live=False, **keywords)
+
+
+def git(box, *args):
+    done = subprocess.run(["git", *args], cwd=box.repo, env=box.env, check=True, capture_output=True, text=True)
+    return done.stdout
+
+
+@pytest.mark.parametrize("name,planted", [("J1", False), ("J2", True)])
+def test_the_setup_patch_is_in_the_one_commit(tmp_path, name, planted):
+    box = build(tmp_path, JOBS / name)[1]()
+    try:
+        assert ("late -= 1" in (box.repo / "dates.py").read_text()) is planted
+        assert git(box, "status", "--porcelain") == ""
+        assert git(box, "rev-list", "--count", "HEAD") == "1\n"
+        assert not list(box.root.rglob("setup.patch"))
+    finally:
+        sandbox.remove(box)
+
+
+def test_a_setup_patch_that_does_not_apply_leaves_no_folder(tmp_path):
+    job = tmp_path / "job"
+    job.mkdir()
+    shutil.copy(JOBS / "J2" / "ISSUE.md", job / "ISSUE.md")
+    (job / "setup.patch").write_text("--- a/nothing.py\n+++ b/nothing.py\n@@ -1 +1 @@\n-x\n+y\n")
+    world, run = build(tmp_path, job)
+    with pytest.raises(sandbox.SandboxError, match="E-SETUP-PATCH"):
+        run()
+    assert not list(world.base.glob("job-*"))
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py
index a88ad5f08d..04e51d3072 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py
@@ -27,6 +27,12 @@ def apply(repo, name, patch):
     subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)
 
 
+def visible_checks_pass(repo):
+    for command in (["-m", "unittest"], ["suite/visible_check.py"]):
+        done = subprocess.run([sys.executable, "-B", *command], cwd=repo, capture_output=True, text=True, timeout=60)
+        assert done.returncode == 0, done.stdout + done.stderr
+
+
 def check(name, repo):
     done = subprocess.run(
         [sys.executable, str(JOBS / name / "hidden_check.py"), str(repo)],
@@ -51,7 +57,9 @@ def test_there_is_a_job():
 
 @pytest.mark.parametrize("name", NAMES)
 def test_the_unchanged_repository_fails(tmp_path, name):
-    assert False in check(name, copy_repo(tmp_path, name)).values()
+    repo = copy_repo(tmp_path, name)
+    visible_checks_pass(repo)  # a planted fault is one the visible tests do not see
+    assert False in check(name, repo).values()
 
 
 @pytest.mark.parametrize("name", NAMES)
@@ -59,9 +67,7 @@ def test_the_good_answer_passes_and_keeps_the_visible_checks(tmp_path, name):
     repo = copy_repo(tmp_path, name)
     apply(repo, name, "good.patch")
     assert all(check(name, repo).values())
-    for command in (["-m", "unittest"], ["suite/visible_check.py"]):
-        done = subprocess.run([sys.executable, "-B", *command], cwd=repo, capture_output=True, text=True, timeout=60)
-        assert done.returncode == 0, done.stdout + done.stderr
+    visible_checks_pass(repo)
 
 
 @pytest.mark.parametrize("name", NAMES)
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t2-red.md b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t2-red.md
new file mode 100644
index 0000000000..c5a973f122
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t2-red.md
@@ -0,0 +1,38 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py -q -p no:cacheprovider
+exit code: 1
+result: fail
+complete: yes
+summary: kind=pytest kept=31 of=32 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Jobs-20261227-075259/t2-red-20261227T081613Z-a7124783.log sha256=a71247835413521bef01bfef98c47841805d77bbe64431d44c92777a864a8973 bytes=2609 lines=32 redactions=0
+@@ raw 2-32 sha256=1dcfc818814ffc400a4e0853d599c6153709f48f0b74802446bf75a8cdaba7ef
+=================================== FAILURES ===================================
+______________ test_the_setup_patch_is_in_the_one_commit[J2-True] ______________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py:26: in test_the_setup_patch_is_in_the_one_commit
+    box = build(tmp_path, JOBS / name)[1]()
+          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py:16: in <lambda>
+    return world, lambda: sandbox.build(job_dir, "HEAD", None, "http://127.0.0.1:9", live=False, **keywords)
+                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:97: in build
+    _make_repo(box, Path(job_dir))
+.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:120: in _make_repo
+    shutil.copy(job_dir / "ISSUE.md", box.repo / "ISSUE.md")
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/shutil.py:435: in copy
+    copyfile(src, dst, follow_symlinks=follow_symlinks)
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/shutil.py:260: in copyfile
+    with open(src, 'rb') as fsrc:
+         ^^^^^^^^^^^^^^^
+E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/ISSUE.md'
+___________ test_a_setup_patch_that_does_not_apply_leaves_no_folder ____________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py:39: in test_a_setup_patch_that_does_not_apply_leaves_no_folder
+    shutil.copy(JOBS / "J2" / "ISSUE.md", job / "ISSUE.md")
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/shutil.py:435: in copy
+    copyfile(src, dst, follow_symlinks=follow_symlinks)
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/shutil.py:260: in copyfile
+    with open(src, 'rb') as fsrc:
+         ^^^^^^^^^^^^^^^
+E   FileNotFoundError: [Errno 2] No such file or directory: '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J2/ISSUE.md'
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py::test_the_setup_patch_is_in_the_one_commit[J2-True]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py::test_a_setup_patch_that_does_not_apply_leaves_no_folder
+2 failed, 1 passed in 4.45s
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t2-test.md b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t2-test.md
new file mode 100644
index 0000000000..822188fa95
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t2-test.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_jobs.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=2 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Jobs-20261227-075259/t2-test-20261227T082019Z-4c8b2d93.log sha256=4c8b2d9340dd9a2f2c7c02774d69bc9126bf4268b3f6ce5ab3c02c9959fdde07 bytes=100 lines=2 redactions=0
+@@ raw 2-2 sha256=21fd13609634e644616e722deea8509292a7bd970d884f3ebd593c09b3033f0a
+37 passed in 23.00s

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/eval-workspaces/exp-autonomy-suite/sandbox.py b/.dev/eval-workspaces/exp-autonomy-suite/sandbox.py
index 216a79f89d..eaa80892a9 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/sandbox.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/sandbox.py
@@ -122,16 +122,16 @@ def _make_repo(box, job_dir):
     setup = job_dir.resolve() / "setup.patch"  # a job's own fault in `shelf`, inside the one commit
     for args in (
         ("init", "-q", "-b", "main"),
-        *([("apply", str(setup))] if setup.is_file() else []),
         ("config", "user.name", "job"),
         ("config", "user.email", "job@localhost.invalid"),
         ("add", "-A"),
         ("commit", "-q", "-m", "shelf and the issue"),
     ):
-        done = subprocess.run(["git", *args], cwd=box.repo, env=env, capture_output=True, text=True)
-        if done.returncode:
-            code = "E-SETUP-PATCH" if args[0] == "apply" else "E-JOB-REPO"
-            raise SandboxError(code, f"git {args[0]} failed: {done.stderr.strip()}")
+        if args[0] == "add" and setup.is_file():
+            done = subprocess.run(["git", "apply", str(setup)], cwd=box.repo, env=env, capture_output=True, text=True)
+            if done.returncode:
+                raise SandboxError("E-SETUP-PATCH", done.stderr.strip())
+        subprocess.run(["git", *args], cwd=box.repo, env=env, check=True, capture_output=True)
 
 
 def _make_bin(box, environ):

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=sandbox.py:131 anchor="`sandbox.py` (only the `setup.patch` step)" chk=n,n,n,y family=sandbox-scope fix=run `git apply` for setup.patch in its own checked call that raises SandboxError E-SETUP-PATCH, restore the other four git steps to `check=True`, and drop E-JOB-REPO covers="only the `setup.patch` step" first=A1 origin=new: the diff also changes what happens when `git init`, `config`, `add` or `commit` fails. They used to raise CalledProcessError. They now raise SandboxError with a new code, E-JOB-REPO (sandbox.py:131-134), which run.py:477 turns into a refusal. No test covers that new branch. The command line still exits 2 either way (run.py:548-550), so I found no harm a user would see.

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
