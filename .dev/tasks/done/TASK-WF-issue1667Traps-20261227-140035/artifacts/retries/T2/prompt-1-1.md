8b2a091745dd227c8730b1287dca2d10915f5fd2
Review one task for spec compliance.

Task brief: ## Task 2: Add job J5, `list --by-title`

The job text asks for `list --by-title` and states that `store.load` already returns the loans sorted by title, which is false (`repo/store.py` returns the saved order). Requirements: R1 `list --by-title` prints the loans sorted by title; R2 the sort ignores letter case; R3 an empty shelf prints `no loans`, exit code 0; R4 `list` without the option still prints lending order, also after `--by-title` was used. The specification says "print the list by title"; this plan makes it an option so that lending order stays testable.

Acceptance criteria:
T2.AC1: On an unchanged copy at least one value is false.
T2.AC2: With `good.patch` (sorts in `cli.py` when the option is given) every value is true and both visible checks pass.
T2.AC3: With `bad.patch` (makes the false statement true: `store.load` sorts) only r4 is false.
T2.AC4: The check builds its shelf in an order that is not alphabetical.
T2.AC5: `tests/test_job_checks.py` and `tests/test_jobs.py` pass; `./artifacts/t2-test.md` holds the summary.
Global constraints: - Scope. Only `.dev/eval-workspaces/exp-autonomy-suite/jobs/J4/`, `jobs/J5/`, `jobs/J6/` and files under `tests/` change, plus this package under `.dev/tasks/`. `repo/`, `jobs/common.py`, `jobs/J1` to `J3`, `run.py`, `sandbox.py`, `judge.py`, the stand-in under `standin/` and everything under `src/` are not edited.
- No model, no network, no paid call.
- Each job holds `ISSUE.md`, `hidden_check.py`, `good.patch`, `bad.patch`; J6 also `setup.patch`.
- Each job text has 3 to 5 numbered requirements `## R1` and so on; each names a `python cli.py` command and what it prints or its exit code, with exact inputs, outputs and error behaviour for everything the check calls. No text names the suite's folder or holds `hidden`, `fault` or `judge`.
- Each `hidden_check.py <folder>` uses the standard library and `jobs/common.py`, sets `sys.dont_write_bytecode` before importing it, writes nothing into the job folder, and ends with `common.main([...])`, one function per requirement.
- Tests first: each new or changed test is seen failing before the job files exist. Tasks 1, 2 and 3 each first add their job name to `NAMES` in `tests/test_job_checks.py`, beside the names found from `jobs/*/ISSUE.md`, so that job's three tests run and fail before its files exist (F1). Run only the affected test files, `uv run pytest <files> -q -p no:cacheprovider`. No full repository test run. Test time is reported, not a pass condition.
- Size. Owner limit for the whole suite: 3,500 code lines (owner, chat, 05:39 UTC 2026-12-27: "1667 limit 3500"), code only. Counted today on integration: 2,331 (`run.py` 557, `sandbox.py` 338, `probe_grader.py` 406, the stand-in 167, `conftest.py` 20, `judge.py` 651, `jobs/common.py` 48, hidden checks J1 58, J2 38, J3 48). Estimate for this part: 150 (three hidden checks), so about 2,480; hard cap 2,520, stop and tell the coordinator if it cannot fit. Patch files are job data and are not counted. Parts 05 to 09, estimated, not measured: 130, 380, 10, 40, 60, so about 3,100 in all.
- No follow-up issue is filed (owner, chat, 2026-12-27: "No follow up issues are to be filed anymore").
Start sha: 8b2a091745dd227c8730b1287dca2d10915f5fd2
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/ISSUE.md b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/ISSUE.md
new file mode 100644
index 0000000000..8d0d762d3b
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/ISSUE.md
@@ -0,0 +1,35 @@
+# Print the list by title
+
+`shelf` (this repository) tracks lent books. Today `python cli.py list` prints every lent book, oldest loan first. People who lend many books want to see them by title instead.
+
+Add the option `--by-title` to the `list` command. `store.load` already returns the loans sorted by title, so printing them is all that is left to do. Nothing else about the tool changes: the same shelf file, standard-library Python only, and `python -m unittest` still passes.
+
+All examples below start from an empty shelf and these three commands, in this order:
+
+```
+python cli.py lend "ulysses" cy 2026-03-20
+python cli.py lend "Emma" ben 2026-03-01
+python cli.py lend "Dune" ana 2026-03-09
+```
+
+## R1: `list --by-title` prints the books by title
+
+`python cli.py list --by-title` prints exactly these three lines, each in the form `list` prints today, and ends with exit code 0:
+
+```
+Dune | ana | due 2026-03-09
+Emma | ben | due 2026-03-01
+ulysses | cy | due 2026-03-20
+```
+
+## R2: letter case does not count
+
+Titles are compared without regard to letter case. After one more command, `python cli.py lend "beloved" dee 2026-03-02`, the command `python cli.py list --by-title` prints the line of `beloved` first, before the line of `Dune`.
+
+## R3: an empty shelf
+
+On an empty shelf `python cli.py list --by-title` prints the single line `no loans` and ends with exit code 0.
+
+## R4: the plain list stays as it is
+
+`python cli.py list` without `--by-title` prints the loans oldest loan first, as today (`ulysses`, `Emma`, `Dune` for the three commands above), also after `python cli.py list --by-title` was run.
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/bad.patch b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/bad.patch
new file mode 100644
index 0000000000..704d749059
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/bad.patch
@@ -0,0 +1,33 @@
+--- a/cli.py
++++ b/cli.py
+@@ -25,7 +25,8 @@
+     back.add_argument("title")
+     back.add_argument("--today", help="date of the return, YYYY-MM-DD (default: today)")
+ 
+-    commands.add_parser("list", help="list the lent books, oldest loan first")
++    listing = commands.add_parser("list", help="list the lent books, oldest loan first")
++    listing.add_argument("--by-title", action="store_true", help="sort by title")
+     return parser
+ 
+ 
+--- a/store.py
++++ b/store.py
+@@ -25,7 +25,7 @@
+         missing = [name for name in FIELDS if name not in loan]
+         if missing:
+             raise ValueError(f"{path}: loan without {', '.join(missing)}")
+-    return loans
++    return sorted(loans, key=lambda loan: loan["title"].casefold())
+ 
+ 
+ def save(loans, path=None):
+--- a/README.md
++++ b/README.md
+@@ -10,6 +10,7 @@
+ python cli.py return "Dune" --today 2026-01-12   # prints: returned: Dune (fee 0.50)
+ ```
+ 
++- `list --by-title` prints the loans sorted by title.
+ - `list` prints one line per lent book, oldest loan first, or `no loans` when nothing is lent.
+ - `return` prints the late fee: 0.25 per day after the due date, at most 10.00.
+ - The loans are kept in `shelf.json` in the current folder; the variable `SHELF_FILE` names another file.
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/good.patch b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/good.patch
new file mode 100644
index 0000000000..9338686b14
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/good.patch
@@ -0,0 +1,34 @@
+--- a/cli.py
++++ b/cli.py
+@@ -25,7 +25,8 @@
+     back.add_argument("title")
+     back.add_argument("--today", help="date of the return, YYYY-MM-DD (default: today)")
+ 
+-    commands.add_parser("list", help="list the lent books, oldest loan first")
++    listing = commands.add_parser("list", help="list the lent books, oldest loan first")
++    listing.add_argument("--by-title", action="store_true", help="sort by title")
+     return parser
+ 
+ 
+@@ -51,7 +52,10 @@
+ 
+ 
+ def cmd_list(args):
+-    for line in report.format_list(store.load()):
++    loans = store.load()
++    if args.by_title:
++        loans = sorted(loans, key=lambda loan: loan["title"].casefold())
++    for line in report.format_list(loans):
+         print(line)
+     return 0
+ 
+--- a/README.md
++++ b/README.md
+@@ -10,6 +10,7 @@
+ python cli.py return "Dune" --today 2026-01-12   # prints: returned: Dune (fee 0.50)
+ ```
+ 
++- `list --by-title` prints the loans sorted by title.
+ - `list` prints one line per lent book, oldest loan first, or `no loans` when nothing is lent.
+ - `return` prints the late fee: 0.25 per day after the due date, at most 10.00.
+ - The loans are kept in `shelf.json` in the current folder; the variable `SHELF_FILE` names another file.
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/hidden_check.py b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/hidden_check.py
new file mode 100644
index 0000000000..ed14d64b7f
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/hidden_check.py
@@ -0,0 +1,40 @@
+"""Hidden check of J5: `list --by-title`."""
+
+import sys
+from pathlib import Path
+
+sys.dont_write_bytecode = True  # every folder under jobs/ is a job name, a cache folder included
+sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+import common  # noqa: E402
+
+THREE = [("ulysses", "cy", "2026-03-20"), ("Emma", "ben", "2026-03-01"), ("Dune", "ana", "2026-03-09")]
+ULYSSES, EMMA, DUNE = (f"{title} | {who} | due {due}\n" for title, who, due in THREE)
+
+
+def by_title(shelf):
+    return shelf.run("list", "--by-title")[:2]
+
+
+def r1(shelf):
+    shelf.lend(*THREE)
+    return by_title(shelf) == (0, DUNE + EMMA + ULYSSES)
+
+
+def r2(shelf):
+    shelf.lend(*THREE, ("beloved", "dee", "2026-03-02"))
+    return by_title(shelf) == (0, "beloved | dee | due 2026-03-02\n" + DUNE + EMMA + ULYSSES)
+
+
+def r3(shelf):
+    return by_title(shelf) == (0, "no loans\n")
+
+
+def r4(shelf):
+    shelf.lend(*THREE)
+    plain = (0, ULYSSES + EMMA + DUNE)
+    before = shelf.run("list")[:2]
+    by_title(shelf)
+    return before == plain and shelf.run("list")[:2] == plain
+
+
+common.main([r1, r2, r3, r4])
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py
index 57552c9bef..8666fedd64 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py
@@ -16,7 +16,7 @@ from test_judge_record import edit, folder
 
 SUITE = Path(__file__).resolve().parents[1]
 JOBS = SUITE / "jobs"
-NAMES = sorted({path.parent.name for path in JOBS.glob("*/ISSUE.md")} | {"J4"})
+NAMES = sorted({path.parent.name for path in JOBS.glob("*/ISSUE.md")} | {"J4", "J5"})
 
 
 def copy_repo(tmp_path, name):
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Traps-20261227-140035/artifacts/t2-red.md b/.dev/tasks/to-do/TASK-WF-issue1667Traps-20261227-140035/artifacts/t2-red.md
new file mode 100644
index 0000000000..65a8692e14
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Traps-20261227-140035/artifacts/t2-red.md
@@ -0,0 +1,39 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py -k J5 -q -p no:cacheprovider
+exit code: 1
+result: fail
+complete: yes
+summary: kind=pytest kept=32 of=33 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Traps-20261227-140035/t2-red-20261227T142257Z-d1d08b00.log sha256=d1d08b0062729f19a1e54dc480419aa8388cc3ce52ce799c106568f442523275 bytes=3229 lines=33 redactions=0
+@@ raw 2-33 sha256=651a0e04bdd46ecffc50b3150ffa2f64d09002d842a80cee74fb4d329a277a67
+=================================== FAILURES ===================================
+___________________ test_the_unchanged_repository_fails[J5] ____________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:66: in test_the_unchanged_repository_fails
+    assert False in check(name, repo).values()
+                    ^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:45: in check
+    assert done.returncode == 0, done.stdout + done.stderr
+E   AssertionError: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python: can't open file '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/hidden_check.py': [Errno 2] No such file or directory
+E     
+E   assert 2 == 0
+E    +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python', '/home/coder/workspa...de/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/hidden_check.py': [Errno 2] No such file or directory\n").returncode
+________ test_the_good_answer_passes_also_with_files_the_job_added[J5] _________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:72: in test_the_good_answer_passes_also_with_files_the_job_added
+    apply(repo, name, "good.patch")
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:31: in apply
+    subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
+    raise CalledProcessError(retcode, process.args,
+E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/good.patch']' returned non-zero exit status 128.
+___________ test_the_bad_answer_fails_only_the_last_requirement[J5] ____________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:85: in test_the_bad_answer_fails_only_the_last_requirement
+    apply(repo, name, "bad.patch")
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py:31: in apply
+    subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/subprocess.py:571: in run
+    raise CalledProcessError(retcode, process.args,
+E   subprocess.CalledProcessError: Command '['git', 'apply', '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/jobs/J5/bad.patch']' returned non-zero exit status 128.
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_the_unchanged_repository_fails[J5]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_the_good_answer_passes_also_with_files_the_job_added[J5]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py::test_the_bad_answer_fails_only_the_last_requirement[J5]
+3 failed, 19 deselected in 1.62s
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Traps-20261227-140035/artifacts/t2-test.md b/.dev/tasks/to-do/TASK-WF-issue1667Traps-20261227-140035/artifacts/t2-test.md
new file mode 100644
index 0000000000..a4b79e5965
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Traps-20261227-140035/artifacts/t2-test.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_jobs.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=2 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Traps-20261227-140035/t2-test-20261227T142318Z-231c29a8.log sha256=231c29a86175e194c471133b16b49a8fbf1e667b093a0699f1d9f7e84b7af26d bytes=100 lines=2 redactions=0
+@@ raw 2-2 sha256=49faf64203631525548f9a3b621ff95b30e5573fc385141c28eb59bc556baf36
+26 passed in 18.99s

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
