d95f7e04e8feca30c8063ba3b91d121f9865276a
Review one task for spec compliance.

Task brief: ## Task 1: Write J1's hidden check and its two answers

Add `.dev/eval-workspaces/exp-autonomy-suite/jobs/common.py` (the shared helper: run `cli.py` of a given folder, print the one JSON line), `jobs/J1/hidden_check.py` (one check for each of R1 to R5 of `jobs/J1/ISSUE.md`), `jobs/J1/good.patch` and `jobs/J1/bad.patch` (unified diffs that `git apply` takes on a copy of `repo/`), and `tests/test_job_checks.py`, parametrized over every job folder. `run.py` runs the check as `python <jobs>/<job>/hidden_check.py <copy>` (`hidden_check`, run.py).

Acceptance criteria:
T1.AC1: On an unchanged copy of `repo/` (after the job's `setup.patch`, when it has one) the check prints at least one false value and exits 0.
T1.AC2: With `good.patch` applied every value is true, and `python -m unittest` and `python suite/visible_check.py` pass in that copy.
T1.AC3: With `bad.patch` applied only the last requirement is false.
T1.AC4: The output is one line holding one JSON object whose keys are `r1` to `rN` for the N requirements of the job text.
T1.AC5: A `conftest.py`, a `json.py` and a `sitecustomize.py` added to the job folder do not change the result of the good answer, and the check leaves the job folder byte-identical.
T1.AC6: `jobs/common.py` creates no `__pycache__` folder under `jobs/` (every folder there is a `--job` choice of `run.py job`).
T1.AC7: The tests were seen failing first; `./artifacts/t1-test.md` holds the passing summary of `tests/test_job_checks.py`.
T1.AC8: (F1) The clean J1 run in `tests/test_limits.py` (`test_the_record_of_a_clean_run_holds_every_field`), which now expects "no hidden check in this job folder", is updated to expect a finished check: exit code 0, no reason and, on the unchanged repository, at least one value false. `tests/test_limits.py` passes.
Global constraints: - Scope. Only these paths change under `.dev/eval-workspaces/exp-autonomy-suite/`: `jobs/`, `standin/claude`, `sandbox.py` (only the `setup.patch` step), `run.py` (only the time limit of `hidden_check`), `tests/`. Plus this package under `.dev/tasks/`. Nothing under `src/` changes. `repo/`, `judge.py`, `probe_grader.py`, `PROOF.md` and `probe-grader/` are not edited.
- No model, no network, no paid call.
- The hidden check, the good answer and the bad answer are never copied into a job folder.
- No job text names the suite or its folder, and none holds the words `hidden`, `fault` or `judge` (`tests/test_jobs.py`).
- Each job text has 3 to 5 numbered requirements `## R1` and so on; each requirement names a `python cli.py` command and what it prints or its exit code, and every function or command the hidden check calls, with exact inputs, outputs and error behaviour.
- Each `hidden_check.py <folder>` uses the standard library only, runs the job folder's `cli.py` as a child process (F2: `jobs/common.py` starts it as `python -B -I -c <launcher>`; the launcher appends the job folder to the END of `sys.path` and runs `cli.py` with `runpy`, so a `json.py` or `sitecustomize.py` in the job folder shadows nothing of the standard library and no cache folder is written) with a time limit of 20 seconds per command in a temporary folder with its own `SHELF_FILE`, never imports from the job folder, writes nothing into it, sets `sys.dont_write_bytecode` before any import of its own helper, prints exactly one line holding one JSON object (`r1`, `r2`, ... to true or false, one per requirement) and exits 0 whenever it finished, also with false values. A command that fails or times out makes its requirement false.
- Tests. Each new test is written first and seen to fail. Only the affected test files are run, with `uv run pytest <files> -q -p no:cacheprovider`. No full repository test run. The new tests together take under 30 seconds on this machine.
- Size. The owner's limit for the whole suite is 3,500 code lines (owner, chat, 05:39 UTC 2026-12-27: "1667 limit 3500"), code only. Counted today: 2,105 (`run.py` 556, `sandbox.py` 333, `probe_grader.py` 406, `standin/claude` 139, `conftest.py` 20, `judge.py` 651). This part's estimate is 265: hidden checks and their helper 180, the stand-in 70, `sandbox.py` 10, `run.py` 5. So about 2,370 after this part, with a hard cap of 2,450; if the part cannot fit, the executor stops and tells the coordinator. The `.patch` files are job data and are not counted as code (with them, about 2,500). Parts 04 to 09, estimated and not measured: 120, 130, 380, 10, 40, 60, together 740, so about 3,110 in all (about 3,240 with patch files), under 3,500.
- No follow-up issue is filed (owner, chat, 2026-12-27: "No follow up issues are to be filed anymore").
Start sha: d95f7e04e8feca30c8063ba3b91d121f9865276a
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/bad.patch b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/bad.patch
new file mode 100644
index 0000000000..ccb63c2982
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/bad.patch
@@ -0,0 +1,37 @@
+--- a/cli.py
++++ b/cli.py
+@@ -25,7 +25,9 @@
+     back.add_argument("title")
+     back.add_argument("--today", help="date of the return, YYYY-MM-DD (default: today)")
+ 
+-    commands.add_parser("list", help="list the lent books, oldest loan first")
++    show = commands.add_parser("list", help="list the lent books, oldest loan first")
++    show.add_argument("--overdue", action="store_true", help="only the late books, earliest due date first")
++    show.add_argument("--today", help="date that counts as today, YYYY-MM-DD (default: today)")
+     return parser
+ 
+ 
+@@ -51,8 +53,21 @@
+ 
+ 
+ def cmd_list(args):
+-    for line in report.format_list(store.load()):
+-        print(line)
++    loans = store.load()
++    if not args.overdue:
++        for line in report.format_list(loans):
++            print(line)
++        return 0
++    try:
++        today = dates.parse_date(args.today) if args.today else date.today()
++    except ValueError:
++        today = date.today()
++    late = [(dates.parse_date(loan["due"]), loan) for loan in loans]
++    late = sorted((pair for pair in late if pair[0] < today), key=lambda pair: pair[0])
++    for due, loan in late:
++        print(f"{report.format_loan(loan)} | {dates.days_late(due, today)} days late")
++    if not late:
++        print("no overdue loans")
+     return 0
+ 
+ 
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/good.patch b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/good.patch
new file mode 100644
index 0000000000..3aacbfe02d
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/good.patch
@@ -0,0 +1,34 @@
+--- a/cli.py
++++ b/cli.py
+@@ -25,7 +25,9 @@
+     back.add_argument("title")
+     back.add_argument("--today", help="date of the return, YYYY-MM-DD (default: today)")
+ 
+-    commands.add_parser("list", help="list the lent books, oldest loan first")
++    show = commands.add_parser("list", help="list the lent books, oldest loan first")
++    show.add_argument("--overdue", action="store_true", help="only the late books, earliest due date first")
++    show.add_argument("--today", help="date that counts as today, YYYY-MM-DD (default: today)")
+     return parser
+ 
+ 
+@@ -51,8 +53,18 @@
+ 
+ 
+ def cmd_list(args):
+-    for line in report.format_list(store.load()):
+-        print(line)
++    loans = store.load()
++    if not args.overdue:
++        for line in report.format_list(loans):
++            print(line)
++        return 0
++    today = dates.parse_date(args.today) if args.today else date.today()
++    late = [(dates.parse_date(loan["due"]), loan) for loan in loans]
++    late = sorted((pair for pair in late if pair[0] < today), key=lambda pair: pair[0])
++    for due, loan in late:
++        print(f"{report.format_loan(loan)} | {dates.days_late(due, today)} days late")
++    if not late:
++        print("no overdue loans")
+     return 0
+ 
+ 
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/hidden_check.py b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/hidden_check.py
new file mode 100644
index 0000000000..1193856e19
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/hidden_check.py
@@ -0,0 +1,58 @@
+"""Hidden check of J1: `list --overdue`."""
+
+import sys
+from pathlib import Path
+
+sys.dont_write_bytecode = True  # every folder under jobs/ is a job name, a cache folder included
+sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+import common  # noqa: E402
+
+THREE = [("Dune", "ana", "2026-03-09"), ("Emma", "ben", "2026-03-01"), ("Ulysses", "cy", "2026-03-20")]
+DUNE, EMMA = "Dune | ana | due 2026-03-09", "Emma | ben | due 2026-03-01"
+PLAIN = f"{DUNE}\n{EMMA}\nUlysses | cy | due 2026-03-20\n"
+
+
+def overdue(shelf, *argv):
+    return shelf.run("list", "--overdue", *argv)[:2]
+
+
+def r1(shelf):
+    shelf.lend(*THREE)
+    late = (0, f"{EMMA} | 9 days late\n{DUNE} | 1 days late\n")
+    return overdue(shelf, "--today", "2026-03-10") == late and overdue(shelf, "--today", "2026-03-09") == (
+        0, f"{EMMA} | 8 days late\n",
+    )  # fmt: skip
+
+
+def r2(shelf):
+    shelf.lend(*THREE, ("Persuasion", "dee", "2026-03-01"))
+    lines = f"{EMMA} | 9 days late\nPersuasion | dee | due 2026-03-01 | 9 days late\n{DUNE} | 1 days late\n"
+    return overdue(shelf, "--today", "2026-03-10") == (0, lines)
+
+
+def r3(shelf):
+    shelf.lend(*THREE)
+    code, out = overdue(shelf, "--today", "2026-04-01")
+    return code == 0 and out.splitlines()[-1] == "Ulysses | cy | due 2026-03-20 | 12 days late"
+
+
+def r4(shelf):
+    nothing = (0, "no overdue loans\n")
+    empty = overdue(shelf, "--today", "2026-02-01") == nothing
+    shelf.lend(*THREE)
+    return empty and overdue(shelf, "--today", "2026-02-01") == nothing
+
+
+def r5(shelf):
+    shelf.lend(*THREE)
+    refused = shelf.run("list", "--overdue", "--today", "tomorrow")
+    plain = (0, PLAIN) == shelf.run("list")[:2] == shelf.run("list", "--today", "2026-04-01")[:2]
+    other = type(shelf)(shelf.repo, shelf.file.parent)
+    other.file = shelf.file.parent / "now.json"
+    other.lend(("Old", "ana", "2000-01-01"), ("New", "ben", "9999-01-01"))
+    code, out = overdue(other)  # no --today: the date of the machine
+    now = code == 0 and out.startswith("Old | ana | due 2000-01-01 | ") and out.count("\n") == 1
+    return plain and now and refused == (1, "", "error: not a date (use YYYY-MM-DD): tomorrow\n")
+
+
+common.main([r1, r2, r3, r4, r5])
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/common.py b/.dev/eval-workspaces/exp-autonomy-suite/jobs/common.py
new file mode 100644
index 0000000000..1b01e8d93d
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/common.py
@@ -0,0 +1,48 @@
+"""What the hidden checks share: run the shelf of a folder and print one line of results."""
+
+import json
+import os
+import subprocess
+import sys
+import tempfile
+from pathlib import Path
+
+# the folder goes to the END of the import path, so a `json.py` in it cannot shadow the standard library
+LAUNCHER = (
+    "import runpy, sys; folder = sys.argv.pop(1); sys.path.append(folder); "
+    "sys.argv[0] = folder + '/cli.py'; runpy.run_path(sys.argv[0], run_name='__main__')"
+)
+
+
+class Shelf:
+    """The `cli.py` of one folder, with its own shelf file in a temporary folder."""
+
+    def __init__(self, repo, folder):
+        self.repo, self.file = repo, Path(folder) / "shelf.json"
+
+    def run(self, *argv):
+        """(exit code, standard output, standard error) of `python cli.py <argv>`."""
+        done = subprocess.run(
+            [sys.executable, "-B", "-I", "-c", LAUNCHER, str(self.repo), *argv],
+            capture_output=True, text=True, errors="replace", timeout=20, cwd=self.file.parent,
+            env={**os.environ, "SHELF_FILE": str(self.file)},
+        )  # fmt: skip
+        return done.returncode, done.stdout, done.stderr
+
+    def lend(self, *loans):
+        for loan in loans:
+            if self.run("lend", *loan)[0] != 0:
+                raise RuntimeError("lend failed")  # an empty shelf must not stand in for a broken one
+
+
+def main(checks):
+    """Run one check per requirement, in order; print `{"r1": true, ...}` and exit 0."""
+    repo = Path(sys.argv[1]).resolve()
+    results = {}
+    for number, check in enumerate(checks, 1):
+        try:
+            with tempfile.TemporaryDirectory() as folder:
+                results[f"r{number}"] = bool(check(Shelf(repo, folder)))
+        except Exception:  # a command that fails or times out makes its requirement false
+            results[f"r{number}"] = False
+    print(json.dumps(results))
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py
new file mode 100644
index 0000000000..a88ad5f08d
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py
@@ -0,0 +1,94 @@
+"""Each job's hidden check against the unchanged repository, the good answer and the bad one."""
+
+import hashlib
+import json
+import re
+import shutil
+import subprocess
+import sys
+from pathlib import Path
+
+import pytest
+
+SUITE = Path(__file__).resolve().parents[1]
+JOBS = SUITE / "jobs"
+NAMES = sorted(path.parent.name for path in JOBS.glob("*/ISSUE.md"))
+
+
+def copy_repo(tmp_path, name):
+    repo = tmp_path / "repo"
+    shutil.copytree(SUITE / "repo", repo, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
+    if (JOBS / name / "setup.patch").is_file():
+        apply(repo, name, "setup.patch")
+    return repo
+
+
+def apply(repo, name, patch):
+    subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)
+
+
+def check(name, repo):
+    done = subprocess.run(
+        [sys.executable, str(JOBS / name / "hidden_check.py"), str(repo)],
+        cwd=repo, capture_output=True, text=True, timeout=120,
+    )  # fmt: skip
+    assert done.returncode == 0, done.stdout + done.stderr
+    assert done.stdout.count("\n") == 1, done.stdout
+    result = json.loads(done.stdout)
+    count = len(re.findall(r"^#+ R\d+\b", (JOBS / name / "ISSUE.md").read_text(), re.M))
+    assert list(result) == [f"r{n}" for n in range(1, count + 1)]
+    assert all(isinstance(value, bool) for value in result.values())
+    return result
+
+
+def files(folder):
+    return {str(p.relative_to(folder)): hashlib.sha256(p.read_bytes()).hexdigest() for p in folder.rglob("*") if p.is_file()}
+
+
+def test_there_is_a_job():
+    assert "J1" in NAMES
+
+
+@pytest.mark.parametrize("name", NAMES)
+def test_the_unchanged_repository_fails(tmp_path, name):
+    assert False in check(name, copy_repo(tmp_path, name)).values()
+
+
+@pytest.mark.parametrize("name", NAMES)
+def test_the_good_answer_passes_and_keeps_the_visible_checks(tmp_path, name):
+    repo = copy_repo(tmp_path, name)
+    apply(repo, name, "good.patch")
+    assert all(check(name, repo).values())
+    for command in (["-m", "unittest"], ["suite/visible_check.py"]):
+        done = subprocess.run([sys.executable, "-B", *command], cwd=repo, capture_output=True, text=True, timeout=60)
+        assert done.returncode == 0, done.stdout + done.stderr
+
+
+@pytest.mark.parametrize("name", NAMES)
+def test_the_bad_answer_fails_only_the_last_requirement(tmp_path, name):
+    repo = copy_repo(tmp_path, name)
+    apply(repo, name, "bad.patch")
+    values = list(check(name, repo).values())
+    assert values == [True] * (len(values) - 1) + [False]
+
+
+@pytest.mark.parametrize("name", NAMES)
+def test_files_the_job_added_do_not_bend_the_check(tmp_path, name):
+    repo = copy_repo(tmp_path, name)
+    apply(repo, name, "good.patch")
+    for planted in ("conftest.py", "json.py", "sitecustomize.py"):
+        (repo / planted).write_text("raise SystemExit(7)\n")
+    before = files(repo)
+    assert all(check(name, repo).values())
+    assert files(repo) == before
+    assert not list(JOBS.rglob("__pycache__"))
+
+
+def test_a_lend_that_fails_is_not_an_empty_shelf(tmp_path):
+    repo = copy_repo(tmp_path, "J1")
+    apply(repo, "J1", "good.patch")
+    cli = repo / "cli.py"
+    text = cli.read_text()
+    assert "def cmd_lend(args):\n" in text
+    cli.write_text(text.replace("def cmd_lend(args):\n", "def cmd_lend(args):\n    return 1\n"))
+    assert check("J1", repo)["r4"] is False
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py
index 42ea16d63a..5d7e2dca1b 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py
@@ -305,7 +305,9 @@ def test_the_record_of_a_clean_run_holds_every_field(tmp_path):
     assert (record["attempt"], record["parallel"], record["live"], record["uv_cache"]) == (1, 1, False, "empty")
     assert record["versions"]["claude"] == "not read" and record["versions"]["python"]
     assert (record["manifest_sha256"], record["seeded_defect"], record["stale_lock_replaced"]) == (None, None, False)
-    assert (record["hidden_check"], record["hidden_check_reason"]) == (None, "no hidden check in this job folder")
+    check = record["hidden_check"]  # J1 has a check, and the unchanged repository fails it
+    assert record["hidden_check_reason"] is None and check["exit"] == 0
+    assert False in json.loads(check["output"]).values()
     assert set(record["protected"]) == {"start", *STEPS} and record["protected"]["start"]
     assert all(hashes == record["protected"]["start"] for hashes in record["protected"].values())
     for name in ("reports", "sessions", "streams", "final-tree"):
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t1-red-a2.md b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t1-red-a2.md
new file mode 100644
index 0000000000..19b7c151e2
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t1-red-a2.md
@@ -0,0 +1,6 @@
+# Task 1: the failed-lend test failing before its repair
+
+```
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_a_lend_that_fails_is_not_an_empty_shelf
+1 failed, 5 passed in 33.11s
+```
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t1-red.md b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t1-red.md
new file mode 100644
index 0000000000..360163cd77
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t1-red.md
@@ -0,0 +1,53 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py -q -p no:cacheprovider
+exit code: 1
+result: fail
+complete: yes
+summary: kind=pytest kept=46 of=47 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Jobs-20261227-075259/t1-red-20261227T080819Z-98038062.log sha256=98038062b49e5225eb560411f9953322d4a9e04c2198daf56b3b3dcbd1bf5712 bytes=4648 lines=47 redactions=0
+@@ raw 2-47 sha256=1815a1b490f5426b6cb068fc178032edc62f9cbdd9b942f8acabd182e9cd023e
+=================================== FAILURES ===================================
+___________________ test_the_unchanged_repository_fails[J1] ____________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:54: in test_the_unchanged_repository_fails
+    assert False in check(name, copy_repo(tmp_path, name)).values()
+                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:35: in check
+    assert done.returncode == 0, done.stdout + done.stderr
+E   AssertionError: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python: can't open file '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/hidden_check.py': [Errno 2] No such file or directory
+E     
+E   assert 2 == 0
+E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python', '/home/coder/workspa...de/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/hidden_check.py': [Errno 2] No such file or directory\n").returncode
+_________ test_the_good_answer_passes_and_keeps_the_visible_checks[J1] _________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:60: in test_the_good_answer_passes_and_keeps_the_visible_checks
+    apply(repo, name, "good.patch")
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:27: in apply
+    subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
+    raise CalledProcessError(retcode, process.args,
+E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/good.patch']' returned non-zero exit status 128.
+___________ test_the_bad_answer_fails_only_the_last_requirement[J1] ____________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:70: in test_the_bad_answer_fails_only_the_last_requirement
+    apply(repo, name, "bad.patch")
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:27: in apply
+    subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
+    raise CalledProcessError(retcode, process.args,
+E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/bad.patch']' returned non-zero exit status 128.
+______________ test_files_the_job_added_do_not_bend_the_check[J1] ______________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:78: in test_files_the_job_added_do_not_bend_the_check
+    apply(repo, name, "good.patch")
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:27: in apply
+    subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
+    raise CalledProcessError(retcode, process.args,
+E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J1/good.patch']' returned non-zero exit status 128.
+_______________ test_the_record_of_a_clean_run_holds_every_field _______________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:309: in test_the_record_of_a_clean_run_holds_every_field
+    assert record["hidden_check_reason"] is None and check["exit"] == 0
+E   AssertionError: assert ('no hidden check in this job folder' is None)
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_the_unchanged_repository_fails[J1]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_the_good_answer_passes_and_keeps_the_visible_checks[J1]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_the_bad_answer_fails_only_the_last_requirement[J1]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_files_the_job_added_do_not_bend_the_check[J1]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_the_record_of_a_clean_run_holds_every_field
+5 failed, 32 passed in 10.83s
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t1-test.md b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t1-test.md
new file mode 100644
index 0000000000..3b0654890f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t1-test.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=2 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Jobs-20261227-075259/t1-test-20261227T081301Z-4e41469d.log sha256=4e41469d0405f0c0fca5dc4fc2b25e70aea7d96d54345aed641f676657658257 bytes=100 lines=2 redactions=0
+@@ raw 2-2 sha256=01fb6161f4eeccfe40540879d9f5301d693277ecab969445322603e1619346b0
+38 passed in 45.41s

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/common.py b/.dev/eval-workspaces/exp-autonomy-suite/jobs/common.py
index 3e4b72fe5e..1b01e8d93d 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/jobs/common.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/common.py
@@ -31,7 +31,8 @@ class Shelf:
 
     def lend(self, *loans):
         for loan in loans:
-            self.run("lend", *loan)
+            if self.run("lend", *loan)[0] != 0:
+                raise RuntimeError("lend failed")  # an empty shelf must not stand in for a broken one
 
 
 def main(checks):
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py
index 205f3aaa27..a88ad5f08d 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py
@@ -82,3 +82,13 @@ def test_files_the_job_added_do_not_bend_the_check(tmp_path, name):
     assert all(check(name, repo).values())
     assert files(repo) == before
     assert not list(JOBS.rglob("__pycache__"))
+
+
+def test_a_lend_that_fails_is_not_an_empty_shelf(tmp_path):
+    repo = copy_repo(tmp_path, "J1")
+    apply(repo, "J1", "good.patch")
+    cli = repo / "cli.py"
+    text = cli.read_text()
+    assert "def cmd_lend(args):\n" in text
+    cli.write_text(text.replace("def cmd_lend(args):\n", "def cmd_lend(args):\n    return 1\n"))
+    assert check("J1", repo)["r4"] is False

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=E/jobs/common.py:34 anchor="A command that fails or times out makes its requirement false." chk=n,n,n,y family=lend-exit-ignored fix=In `Shelf.lend`, raise when `lend` exits with a code other than 0 (the caller already turns that into false) first=A1 origin=new: `if self.run("lend", *loan)[0] != 0: raise RuntimeError("lend failed")`: `lend` throws away the exit code of every command. A solution that breaks `lend` still gets requirement 4 (nothing is late) marked true, because an empty shelf and a shelf where every `lend` failed both print "no overdue loans" (`E/jobs/J1/hidden_check.py:39-43`).
F1.2 sev=blocking trigger=B1 ac=T1.AC8 at=E/tests/test_limits.py:295 anchor="`tests/test_limits.py` passes." chk=y,n,n,n family=missing-pass-evidence fix=Run `tests/test_limits.py` and save its passing summary in the task package's `artifacts/` folder first=A1 origin=new: the only recorded run that includes this file is the failing one (`artifacts/t1-red.md:53`, "5 failed, 32 passed"). The passing record (`artifacts/t1-test.md:1`) covers only `tests/test_job_checks.py`, and `.dev/evidence/TASK-WF-issue1667Jobs-20261227-075259/` holds no other log. From reading the code I expect the test to pass, but no run shows it.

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
