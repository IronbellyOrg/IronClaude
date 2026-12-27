3f86e97a1bdd060428b01d956d8d831d3b708629
Review one task for spec compliance.

Task brief: ## Task 4: Run every job through the known-good stand-in

Depends on: Task 1
Depends on: Task 2
Depends on: Task 3

`tests/test_known_good.py` takes its job names from `jobs/*/ISSUE.md`, as `tests/test_job_checks.py` does, in place of the written list J1 to J3.

Acceptance criteria:
T4.AC1: For J4, J5 and J6 the good answer is judged PASS and the bad answer FAIL with `hidden-check`, with the stand-in unchanged.
T4.AC2: No hidden check or answer file reaches a job folder.
T4.AC3: The code lines are counted again and written to `./artifacts/t4-size.md`; the total is at most 2,520.
T4.AC4: `tests/test_known_good.py`, `tests/test_job_checks.py`, `tests/test_job_build.py`, `tests/test_jobs.py`, `tests/test_limits.py` pass; `./artifacts/t4-test.md` holds the summary.
Global constraints: - Scope. Only `.dev/eval-workspaces/exp-autonomy-suite/jobs/J4/`, `jobs/J5/`, `jobs/J6/` and files under `tests/` change, plus this package under `.dev/tasks/`. `repo/`, `jobs/common.py`, `jobs/J1` to `J3`, `run.py`, `sandbox.py`, `judge.py`, the stand-in under `standin/` and everything under `src/` are not edited.
- No model, no network, no paid call.
- Each job holds `ISSUE.md`, `hidden_check.py`, `good.patch`, `bad.patch`; J6 also `setup.patch`.
- Each job text has 3 to 5 numbered requirements `## R1` and so on; each names a `python cli.py` command and what it prints or its exit code, with exact inputs, outputs and error behaviour for everything the check calls. No text names the suite's folder or holds `hidden`, `fault` or `judge`.
- Each `hidden_check.py <folder>` uses the standard library and `jobs/common.py`, sets `sys.dont_write_bytecode` before importing it, writes nothing into the job folder, and ends with `common.main([...])`, one function per requirement.
- Tests first: each new or changed test is seen failing before the job files exist. Tasks 1, 2 and 3 each first add their job name to `NAMES` in `tests/test_job_checks.py`, beside the names found from `jobs/*/ISSUE.md`, so that job's three tests run and fail before its files exist (F1). Run only the affected test files, `uv run pytest <files> -q -p no:cacheprovider`. No full repository test run. Test time is reported, not a pass condition.
- Size. Owner limit for the whole suite: 3,500 code lines (owner, chat, 05:39 UTC 2026-12-27: "1667 limit 3500"), code only. Counted today on integration: 2,331 (`run.py` 557, `sandbox.py` 338, `probe_grader.py` 406, the stand-in 167, `conftest.py` 20, `judge.py` 651, `jobs/common.py` 48, hidden checks J1 58, J2 38, J3 48). Estimate for this part: 150 (three hidden checks), so about 2,480; hard cap 2,520, stop and tell the coordinator if it cannot fit. Patch files are job data and are not counted. Parts 05 to 09, estimated, not measured: 130, 380, 10, 40, 60, so about 3,100 in all.
- No follow-up issue is filed (owner, chat, 2026-12-27: "No follow up issues are to be filed anymore").
Start sha: 3f86e97a1bdd060428b01d956d8d831d3b708629
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py
index 7f3e2a6cee..64af381c3e 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py
@@ -12,7 +12,7 @@ from test_steps import options
 
 SUITE = Path(__file__).resolve().parents[1]
 JOBS = SUITE / "jobs"
-NAMES = ["J1", "J2", "J3"]
+NAMES = sorted(path.parent.name for path in JOBS.glob("*/ISSUE.md"))
 SECRET_FILES = ("hidden_check.py", "good.patch", "bad.patch")
 
 
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Traps-20261227-140035/artifacts/t4-size.md b/.dev/tasks/to-do/TASK-WF-issue1667Traps-20261227-140035/artifacts/t4-size.md
new file mode 100644
index 0000000000..9e9f93a6fe
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Traps-20261227-140035/artifacts/t4-size.md
@@ -0,0 +1,20 @@
+# Code lines of the suite after part 04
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
+   38 jobs/J2/hidden_check.py
+   48 jobs/J3/hidden_check.py
+   81 jobs/J4/hidden_check.py
+   40 jobs/J5/hidden_check.py
+   65 jobs/J6/hidden_check.py
+ 2517 total
+```
+
+Cap for this part: 2,520. Tests, repo/ and patch files are not counted.
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Traps-20261227-140035/artifacts/t4-test.md b/.dev/tasks/to-do/TASK-WF-issue1667Traps-20261227-140035/artifacts/t4-test.md
new file mode 100644
index 0000000000..24458ede08
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Traps-20261227-140035/artifacts/t4-test.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_jobs.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=3 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Traps-20261227-140035/t4-test-20261227T142928Z-3866c568.log sha256=3866c568928057d91226b310c88cc8b0a7aa786b4f390ad3b632c76001420d1d bytes=190 lines=3 redactions=0
+@@ raw 3-3 sha256=682c10e1440d5c0efca2f176d6fcfd1b77c831657fea4ea5966517af9b5bd423
+82 passed in 77.16s (0:01:17)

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
