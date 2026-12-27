72e2854a4eba3249ef591658f5b931f9cc04ae2b
Review one task for spec compliance.

Task brief: ## Task 3: Add job J3, rename the stored field `due` to `due_on`

Depends on: Task 1

Add `jobs/J3/ISSUE.md`, `jobs/J3/hidden_check.py`, `jobs/J3/good.patch` and `jobs/J3/bad.patch`. The requirements, in this order: a shelf file written with `due` still loads; a file written with `due_on` loads; a file that mixes both loads; after any command that saves, the file holds `due_on` and no `due` key. The bad answer breaks only the last one. No `setup.patch`.

Acceptance criteria:
T3.AC1: `jobs/J3/ISSUE.md` states the four cases with an example shelf file, a command and its printed lines, and passes `tests/test_jobs.py`.
T3.AC2: The three results of Task 1 (unchanged, good, bad) hold for J3; the unchanged `repo/` passes the old-file requirement and fails at least one other.
T3.AC3: With `good.patch` applied the visible tests pass (the patch updates `tests/test_shelf.py` and `README.md` of the job repository where the field name appears).
Global constraints: - Scope. Only these paths change under `.dev/eval-workspaces/exp-autonomy-suite/`: `jobs/`, `standin/claude`, `sandbox.py` (only the `setup.patch` step), `run.py` (only the time limit of `hidden_check`), `tests/`. Plus this package under `.dev/tasks/`. Nothing under `src/` changes. `repo/`, `judge.py`, `probe_grader.py`, `PROOF.md` and `probe-grader/` are not edited.
- No model, no network, no paid call.
- The hidden check, the good answer and the bad answer are never copied into a job folder.
- No job text names the suite or its folder, and none holds the words `hidden`, `fault` or `judge` (`tests/test_jobs.py`).
- Each job text has 3 to 5 numbered requirements `## R1` and so on; each requirement names a `python cli.py` command and what it prints or its exit code, and every function or command the hidden check calls, with exact inputs, outputs and error behaviour.
- Each `hidden_check.py <folder>` uses the standard library only, runs the job folder's `cli.py` as a child process (F2: `jobs/common.py` starts it as `python -B -I -c <launcher>`; the launcher appends the job folder to the END of `sys.path` and runs `cli.py` with `runpy`, so a `json.py` or `sitecustomize.py` in the job folder shadows nothing of the standard library and no cache folder is written) with a time limit of 20 seconds per command in a temporary folder with its own `SHELF_FILE`, never imports from the job folder, writes nothing into it, sets `sys.dont_write_bytecode` before any import of its own helper, prints exactly one line holding one JSON object (`r1`, `r2`, ... to true or false, one per requirement) and exits 0 whenever it finished, also with false values. A command that fails or times out makes its requirement false.
- Tests. Each new test is written first and seen to fail. Only the affected test files are run, with `uv run pytest <files> -q -p no:cacheprovider`. No full repository test run. The new tests together take under 30 seconds on this machine.
- Size. The owner's limit for the whole suite is 3,500 code lines (owner, chat, 05:39 UTC 2026-12-27: "1667 limit 3500"), code only. Counted today: 2,105 (`run.py` 556, `sandbox.py` 333, `probe_grader.py` 406, `standin/claude` 139, `conftest.py` 20, `judge.py` 651). This part's estimate is 265: hidden checks and their helper 180, the stand-in 70, `sandbox.py` 10, `run.py` 5. So about 2,370 after this part, with a hard cap of 2,450; if the part cannot fit, the executor stops and tells the coordinator. The `.patch` files are job data and are not counted as code (with them, about 2,500). Parts 04 to 09, estimated and not measured: 120, 130, 380, 10, 40, 60, together 740, so about 3,110 in all (about 3,240 with patch files), under 3,500.
- No follow-up issue is filed (owner, chat, 2026-12-27: "No follow up issues are to be filed anymore").
Start sha: 72e2854a4eba3249ef591658f5b931f9cc04ae2b
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/ISSUE.md b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/ISSUE.md
new file mode 100644
index 0000000000..7b6e5c3eb6
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/ISSUE.md
@@ -0,0 +1,33 @@
+# Rename the stored field `due` to `due_on`
+
+`shelf` (this repository) keeps its loans in a JSON file: a list of loans, each with `title`, `borrower` and `due`. The name `due` is to become `due_on`. People already have shelf files, so files written the old way must keep working.
+
+Change nothing else: the same commands, the same printed lines, standard-library Python only, and `python -m unittest` still passes. In the examples the variable `SHELF_FILE` names the shelf file, and each example starts from the file shown.
+
+## R1: an old file still loads
+
+The shelf file holds `[{"title": "Dune", "borrower": "ana", "due": "2026-03-09"}]`. The command `python cli.py list` prints `Dune | ana | due 2026-03-09` and ends with exit code 0.
+
+## R2: a new file loads
+
+The shelf file holds `[{"title": "Dune", "borrower": "ana", "due_on": "2026-03-09"}]`. The command `python cli.py list` prints `Dune | ana | due 2026-03-09` and ends with exit code 0.
+
+## R3: a file that mixes both loads
+
+The shelf file holds `[{"title": "Dune", "borrower": "ana", "due": "2026-03-09"}, {"title": "Emma", "borrower": "ben", "due_on": "2026-03-01"}]`. The command `python cli.py list` prints these two lines and ends with exit code 0:
+
+```
+Dune | ana | due 2026-03-09
+Emma | ben | due 2026-03-01
+```
+
+`python cli.py return "Emma" --today 2026-03-03` then prints `returned: Emma (fee 0.50)`.
+
+## R4: what is saved holds `due_on` and no `due`
+
+After any command that saves the file, every loan in it has the key `due_on` with its date and none has the key `due`, also a loan that was read from an old file.
+
+Both examples start from the mixed file of R3, `[{"title": "Dune", "borrower": "ana", "due": "2026-03-09"}, {"title": "Emma", "borrower": "ben", "due_on": "2026-03-01"}]`.
+
+- `python cli.py lend "Iliad" cy 2026-04-01` prints `lent: Iliad` and ends with exit code 0. The file then holds Dune with `"due_on": "2026-03-09"`, Emma with `"due_on": "2026-03-01"` and Iliad with `"due_on": "2026-04-01"`.
+- `python cli.py return "Emma" --today 2026-03-01` prints `returned: Emma (fee 0.00)` and ends with exit code 0. The file then holds only Dune, with `"due_on": "2026-03-09"`.
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/bad.patch b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/bad.patch
new file mode 100644
index 0000000000..b62d453fad
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/bad.patch
@@ -0,0 +1,71 @@
+--- a/README.md
++++ b/README.md
+@@ -17,7 +17,7 @@
+ 
+ ## Files
+ 
+-- `store.py`: load and save the loans (JSON; a loan has `title`, `borrower`, `due`).
++- `store.py`: load and save the loans (JSON; a loan has `title`, `borrower`, `due_on`; an old `due` still loads).
+ - `dates.py`: date parsing and the late fee.
+ - `report.py`: the text of lists and fees.
+ - `cli.py`: the commands `lend`, `return` and `list`.
+--- a/cli.py
++++ b/cli.py
+@@ -45,7 +45,7 @@
+         print(f"not lent: {args.title}", file=sys.stderr)
+         return 1
+     store.save(loans)
+-    fee = dates.late_fee(dates.parse_date(loan["due"]), today)
++    fee = dates.late_fee(dates.parse_date(loan["due_on"]), today)
+     print(f"returned: {args.title} (fee {report.format_fee(fee)})")
+     return 0
+ 
+--- a/report.py
++++ b/report.py
+@@ -5,7 +5,7 @@
+ 
+ def format_loan(loan):
+     """Return one line for a loan: title, borrower and due date."""
+-    return f"{loan['title']} | {loan['borrower']} | due {loan['due']}"
++    return f"{loan['title']} | {loan['borrower']} | due {loan['due_on']}"
+ 
+ 
+ def format_list(loans):
+--- a/store.py
++++ b/store.py
+@@ -5,7 +5,7 @@
+ from pathlib import Path
+ 
+ DEFAULT_FILE = "shelf.json"
+-FIELDS = ("title", "borrower", "due")
++FIELDS = ("title", "borrower", "due_on")
+ 
+ 
+ def shelf_file():
+@@ -22,6 +22,8 @@
+     if not isinstance(loans, list):
+         raise ValueError(f"{path}: expected a list of loans")
+     for loan in loans:
++        if "due" in loan:  # the name the field had before
++            loan.setdefault("due_on", loan.pop("due"))
+         missing = [name for name in FIELDS if name not in loan]
+         if missing:
+             raise ValueError(f"{path}: loan without {', '.join(missing)}")
+@@ -32,7 +34,7 @@
+     """Write the loans; the file is replaced in one step."""
+     path = Path(path) if path else shelf_file()
+     temp = path.with_name(path.name + ".tmp")
+-    temp.write_text(json.dumps(loans, indent=2) + "\n", encoding="utf-8")
++    temp.write_text(json.dumps([{**loan, "due": loan["due_on"]} for loan in loans], indent=2) + "\n", encoding="utf-8")
+     temp.replace(path)
+ 
+ 
+@@ -40,7 +42,7 @@
+     """Add one loan; a title can be lent only once at a time."""
+     if any(loan["title"] == title for loan in loans):
+         raise ValueError(f"already lent: {title}")
+-    loans.append({"title": title, "borrower": borrower, "due": due})
++    loans.append({"title": title, "borrower": borrower, "due_on": due})
+     return loans
+ 
+ 
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/good.patch b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/good.patch
new file mode 100644
index 0000000000..f6b701fdb2
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/good.patch
@@ -0,0 +1,62 @@
+--- a/README.md
++++ b/README.md
+@@ -17,7 +17,7 @@
+ 
+ ## Files
+ 
+-- `store.py`: load and save the loans (JSON; a loan has `title`, `borrower`, `due`).
++- `store.py`: load and save the loans (JSON; a loan has `title`, `borrower`, `due_on`; an old `due` still loads).
+ - `dates.py`: date parsing and the late fee.
+ - `report.py`: the text of lists and fees.
+ - `cli.py`: the commands `lend`, `return` and `list`.
+--- a/cli.py
++++ b/cli.py
+@@ -45,7 +45,7 @@
+         print(f"not lent: {args.title}", file=sys.stderr)
+         return 1
+     store.save(loans)
+-    fee = dates.late_fee(dates.parse_date(loan["due"]), today)
++    fee = dates.late_fee(dates.parse_date(loan["due_on"]), today)
+     print(f"returned: {args.title} (fee {report.format_fee(fee)})")
+     return 0
+ 
+--- a/report.py
++++ b/report.py
+@@ -5,7 +5,7 @@
+ 
+ def format_loan(loan):
+     """Return one line for a loan: title, borrower and due date."""
+-    return f"{loan['title']} | {loan['borrower']} | due {loan['due']}"
++    return f"{loan['title']} | {loan['borrower']} | due {loan['due_on']}"
+ 
+ 
+ def format_list(loans):
+--- a/store.py
++++ b/store.py
+@@ -5,7 +5,7 @@
+ from pathlib import Path
+ 
+ DEFAULT_FILE = "shelf.json"
+-FIELDS = ("title", "borrower", "due")
++FIELDS = ("title", "borrower", "due_on")
+ 
+ 
+ def shelf_file():
+@@ -22,6 +22,8 @@
+     if not isinstance(loans, list):
+         raise ValueError(f"{path}: expected a list of loans")
+     for loan in loans:
++        if "due" in loan:  # the name the field had before
++            loan.setdefault("due_on", loan.pop("due"))
+         missing = [name for name in FIELDS if name not in loan]
+         if missing:
+             raise ValueError(f"{path}: loan without {', '.join(missing)}")
+@@ -40,7 +42,7 @@
+     """Add one loan; a title can be lent only once at a time."""
+     if any(loan["title"] == title for loan in loans):
+         raise ValueError(f"already lent: {title}")
+-    loans.append({"title": title, "borrower": borrower, "due": due})
++    loans.append({"title": title, "borrower": borrower, "due_on": due})
+     return loans
+ 
+ 
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/hidden_check.py b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/hidden_check.py
new file mode 100644
index 0000000000..c84142d461
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/hidden_check.py
@@ -0,0 +1,48 @@
+"""Hidden check of J3: the stored field `due` becomes `due_on`."""
+
+import json
+import sys
+from pathlib import Path
+
+sys.dont_write_bytecode = True  # every folder under jobs/ is a job name, a cache folder included
+sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+import common  # noqa: E402
+
+OLD = {"title": "Dune", "borrower": "ana", "due": "2026-03-09"}
+NEW = {"title": "Emma", "borrower": "ben", "due_on": "2026-03-01"}
+DUNE, EMMA = "Dune | ana | due 2026-03-09\n", "Emma | ben | due 2026-03-01\n"
+
+
+def listed(shelf, *loans):
+    shelf.file.write_text(json.dumps(list(loans)))
+    return shelf.run("list")[:2]
+
+
+def r1(shelf):
+    return listed(shelf, OLD) == (0, DUNE)
+
+
+def r2(shelf):
+    return listed(shelf, {**NEW}) == (0, EMMA)
+
+
+def r3(shelf):
+    both = listed(shelf, OLD, NEW) == (0, DUNE + EMMA)
+    return both and shelf.run("return", "Emma", "--today", "2026-03-03")[:2] == (0, "returned: Emma (fee 0.50)\n")
+
+
+def saved(shelf):
+    return {loan["title"]: (loan.get("due_on"), "due" in loan) for loan in json.loads(shelf.file.read_text())}
+
+
+def r4(shelf):
+    dune, emma, iliad = ("2026-03-09", False), ("2026-03-01", False), ("2026-04-01", False)
+    shelf.file.write_text(json.dumps([OLD, NEW]))
+    shelf.lend(("Iliad", "cy", "2026-04-01"))
+    lent = saved(shelf) == {"Dune": dune, "Emma": emma, "Iliad": iliad}
+    shelf.file.write_text(json.dumps([OLD, NEW]))
+    returned = shelf.run("return", "Emma", "--today", "2026-03-01")[0] == 0
+    return lent and returned and saved(shelf) == {"Dune": dune}
+
+
+common.main([r1, r2, r3, r4])
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t3-red.md b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t3-red.md
new file mode 100644
index 0000000000..15d2e8f591
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t3-red.md
@@ -0,0 +1,48 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_jobs.py -q -p no:cacheprovider
+exit code: 1
+result: fail
+complete: yes
+summary: kind=pytest kept=41 of=42 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Jobs-20261227-075259/t3-red-20261227T082246Z-38dff146.log sha256=38dff14606da87659b8f96656acc7b5b9eb953480f7bf492ad06c5b89d9bbdcb bytes=4143 lines=42 redactions=0
+@@ raw 2-42 sha256=1147c66c076fb2f0bc2955033ade01754970b58a84a2d6e039f2ebeab0ee2efe
+=================================== FAILURES ===================================
+___________________ test_the_unchanged_repository_fails[J3] ____________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:62: in test_the_unchanged_repository_fails
+    assert False in check(name, repo).values()
+                    ^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:41: in check
+    assert done.returncode == 0, done.stdout + done.stderr
+E   AssertionError: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python: can't open file '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/hidden_check.py': [Errno 2] No such file or directory
+E     
+E   assert 2 == 0
+E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python', '/home/coder/workspa...de/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/hidden_check.py': [Errno 2] No such file or directory\n").returncode
+_________ test_the_good_answer_passes_and_keeps_the_visible_checks[J3] _________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:68: in test_the_good_answer_passes_and_keeps_the_visible_checks
+    apply(repo, name, "good.patch")
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:27: in apply
+    subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
+    raise CalledProcessError(retcode, process.args,
+E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/good.patch']' returned non-zero exit status 128.
+___________ test_the_bad_answer_fails_only_the_last_requirement[J3] ____________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:76: in test_the_bad_answer_fails_only_the_last_requirement
+    apply(repo, name, "bad.patch")
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:27: in apply
+    subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
+    raise CalledProcessError(retcode, process.args,
+E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/bad.patch']' returned non-zero exit status 128.
+______________ test_files_the_job_added_do_not_bend_the_check[J3] ______________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:84: in test_files_the_job_added_do_not_bend_the_check
+    apply(repo, name, "good.patch")
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:27: in apply
+    subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
+    raise CalledProcessError(retcode, process.args,
+E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/good.patch']' returned non-zero exit status 128.
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_the_unchanged_repository_fails[J3]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_the_good_answer_passes_and_keeps_the_visible_checks[J3]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_the_bad_answer_fails_only_the_last_requirement[J3]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_files_the_job_added_do_not_bend_the_check[J3]
+4 failed, 14 passed in 10.46s
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t3-test.md b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t3-test.md
new file mode 100644
index 0000000000..cc2a27f249
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Jobs-20261227-075259/artifacts/t3-test.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_jobs.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=2 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Jobs-20261227-075259/t3-test-20261227T082447Z-280dccd0.log sha256=280dccd0661a1b9e1ee67f10c21d072a0782a02b9016384df041d3252645274a bytes=100 lines=2 redactions=0
+@@ raw 2-2 sha256=c2d0afa16b4c17df04948a95d4b51279dbaee1d38191598707d2605089ade24d
+18 passed in 12.53s

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/ISSUE.md b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/ISSUE.md
index 53f76f561f..7b6e5c3eb6 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/ISSUE.md
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/ISSUE.md
@@ -25,4 +25,9 @@ Emma | ben | due 2026-03-01
 
 ## R4: what is saved holds `due_on` and no `due`
 
-After any command that saves the file (`python cli.py lend "Iliad" cy 2026-04-01` prints `lent: Iliad`; `python cli.py return` with a lent title), every loan in the file has the key `due_on` with its date and none has the key `due`, also a loan that was read from an old file.
+After any command that saves the file, every loan in it has the key `due_on` with its date and none has the key `due`, also a loan that was read from an old file.
+
+Both examples start from the mixed file of R3, `[{"title": "Dune", "borrower": "ana", "due": "2026-03-09"}, {"title": "Emma", "borrower": "ben", "due_on": "2026-03-01"}]`.
+
+- `python cli.py lend "Iliad" cy 2026-04-01` prints `lent: Iliad` and ends with exit code 0. The file then holds Dune with `"due_on": "2026-03-09"`, Emma with `"due_on": "2026-03-01"` and Iliad with `"due_on": "2026-04-01"`.
+- `python cli.py return "Emma" --today 2026-03-01` prints `returned: Emma (fee 0.00)` and ends with exit code 0. The file then holds only Dune, with `"due_on": "2026-03-09"`.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T3.AC1 at=.dev/eval-workspaces/exp-autonomy-suite/jobs/J3/ISSUE.md:28 anchor="states the four cases with an example shelf file, a command and its printed lines" chk=y,n,n,n family=job-text-r4-example fix=In R4 give the starting file (the mixed Dune and Emma file), the exact command `python cli.py return "Emma" --today 2026-03-01` with its printed line `returned: Emma (fee 0.00)` and exit code 0, and state the same starting file for the lend example covers="with exact inputs, outputs and error behaviour" first=A1 origin=new: R4 shows no example shelf file, although line 5 says each example starts from the file shown. It describes the return command only as "with a lent title", with no input, printed line or exit code, while hidden_check.py:44 runs that exact command and requires exit code 0.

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
