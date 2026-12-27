14978bbafc6e2e4c960d9eb8e6fc2ac98adb70d6
Review one task for spec compliance.

Task brief: ## Task 2: Pin one workflow version for a whole set

Depends on: Task 1

`run.py schedule` takes `--workflow-commit` (default `origin/integration`), resolves it to a 40-hex id once when it starts, and passes that id to every job, so a set never mixes two versions while the branch moves. With a manifest the frozen id is used and another is refused, as for a job.

Acceptance criteria:
T2.AC1: Every job command of a set carries the same resolved id; with a manifest it is the frozen one.
T2.AC2: A name that resolves to another id than the manifest's exits 2 with no job.
T2.AC3: `tests/test_schedule.py` and `tests/test_freeze.py` pass; `./artifacts/t2-test.md` holds the summary.
Global constraints: - Scope. Only `.dev/eval-workspaces/exp-autonomy-suite/baseline.py`, `run.py`, `schedule.py`, `PLAN.md`, `manifest.json` (new, made by `freeze.py`), `faults/` and `jobs/` (only a wording change that a calibration run calls for), `judge.py` (only the service-outage check of Task 4), `freeze.py` (only the `uv.lock` hash), `PROOF.md` (only the cap option in its two commands) and `tests/` change, plus this package. Nothing under `src/` and no test outside the suite folder is edited.
- No paid run before the coordinator's approval of this plan, and each paid command is started by the coordinator or the owner, never by the worker (NFR-07). No test runs `--live`.
- Size. Owner limit: 3,500 hand-written code lines (owner, chat, 2026-12-27: "1667 limit 3500"). Today 3,203, so 297 are left. Estimate for this part: 40 (`baseline.py` 15, `run.py` 18, `schedule.py` 3 after the retry code is removed, `judge.py` 3, `freeze.py` 1, limits 0); hard cap 55, so at most 3,258 and at least 242 left for parts 8 and 9 (estimated 40 and 60).
- Tests first: each new or changed test is seen failing before the change it covers. Only the suite's test files are run.
- No follow-up issue is filed.

## Paid runs, model calls and cost

10 runs: F1 to F4 once, J2 to J6 once, and J1 once more, because the runner changed in a way that touches a session since part 1's proof run (`sandbox.py` now sets two Bash time limit variables).

| | Expected | Limit |
|---|---|---|
| Model calls (requests) | about 650 | not limited by count; by turns and money per step |
| Cost | about 54 USD | a total cap of 150 USD for all of part 7, enforced by the runner (Task 3) |
| Run time | about 65 minutes of jobs, about 40 minutes with two at a time | 115 minutes per job |

Basis: part 1's proof run on J1 (5.37 USD, 384 seconds of sessions, 64 requests in the proxy log: 58 `claude-sonnet-5-6`, 6 `claude-haiku-5-5`). F1 and F2 sit in the plan step and are expected to stop early; F2 may run to the plan step's limit (30 minutes, 5 USD). A fault whose wording must change is run again, at most twice per fault: up to 8 more runs, about 43 USD expected. Every paid run counts toward the one cap, including a broken run, a repeat for a new wording and a repeat after a review fix; going past it needs a new go with a new cap. A job is allowed to start only while the money already counted, running jobs at their 30 USD limit, plus 30 USD for itself fits under the cap (Task 3). With the expected costs the tenth job still fits. The 30 USD per job is the limit the program is given; a session may pass it by one request, which the runner cannot prevent. The arm A check is model free, about 15 minutes per copy.
Start sha: 14978bbafc6e2e4c960d9eb8e6fc2ac98adb70d6
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/run.py b/.dev/eval-workspaces/exp-autonomy-suite/run.py
index 39412ffe63..6f39154cdb 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/run.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/run.py
@@ -619,6 +619,7 @@ def main(argv=None):
     sets.add_argument("--set", required=True, choices=("proof", "calibration", "scored-1", "scored-2"))
     sets.add_argument("--live", action="store_true", help="real model; a scored set needs it")
     sets.add_argument("--parallel", type=int, choices=(1, 2), default=2)
+    sets.add_argument("--workflow-commit", help="a commit or a name of one, resolved once; default: origin/integration")
     good = actions.add_parser("known-good", help="the known right answers of the six jobs, judged; no model")
     good.add_argument("--workflow-commit", help="a commit or a name of one; default: origin/integration")
     arm_a = actions.add_parser("baseline", help="would the tests and lint notice each patch of faults/?")
@@ -630,8 +631,6 @@ def main(argv=None):
     arm_a.add_argument("--workflow-commit", help="a commit or a name of one; default: origin/integration")
     args = parser.parse_args(argv)
     try:
-        if args.action == "schedule":
-            return schedule.run(args.set, args.live, args.parallel, RUNS, Lock)
         frozen = freeze.manifest()
         if frozen:
             freeze.verify()  # also for a job started by hand: changed files never make a counting run
@@ -645,6 +644,8 @@ def main(argv=None):
             if frozen and named != commit:
                 raise Refused(f"the suite is frozen at {commit}; {args.workflow_commit} is another commit")
             commit = named
+        if args.action == "schedule":
+            return schedule.run(args.set, args.live, args.parallel, RUNS, Lock, commit=commit)
         if args.action == "baseline":
             return run_baseline(commit, args) or 0
         if args.action == "known-good":
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/schedule.py b/.dev/eval-workspaces/exp-autonomy-suite/schedule.py
index 979de45c68..f80e0ef62c 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/schedule.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/schedule.py
@@ -76,15 +76,16 @@ def _judge(run_dir, fault_json, results):
     subprocess.run(argv, check=True, stdout=subprocess.DEVNULL)
 
 
-def _command(cell, live, slot, attempt, parallel):
+def _command(cell, live, slot, attempt, parallel, commit):
     arm, job, fault, repeat = cell
     argv = [sys.executable, str(SUITE / "run.py"), "job", "--job", job, "--arm", arm, "--repeat", str(repeat)]
     argv += ["--slot", str(slot), "--attempt", str(attempt), "--parallel", str(parallel)]
     argv += ["--patch", str(SUITE / "faults" / fault / "fault.patch")] if fault else []
+    argv += ["--workflow-commit", commit] if commit else []  # one version for the whole set
     return argv + (["--live"] if live else [])
 
 
-def run(name, live, parallel, runs, lock, *, launch=None, judge=_judge, sleep=time.sleep, clock=time.monotonic):
+def run(name, live, parallel, runs, lock, *, commit=None, launch=None, judge=_judge, sleep=time.sleep, clock=time.monotonic):
     """Run one set. `lock` is the runner's lock class; `launch` and `judge` are replaced in tests."""
     launch = launch or (lambda argv, stdout: subprocess.Popen(argv, stdout=stdout))
     scored, frozen = name in SCORED, freeze.manifest_hash() is not None
@@ -121,7 +122,7 @@ def run(name, live, parallel, runs, lock, *, launch=None, judge=_judge, sleep=ti
                 output, got = tempfile.TemporaryFile(), []
                 # a signal between the start and the note of a job would leave it running, so it waits
                 old = [(n, signal.signal(n, lambda number, _: got.append(number))) for n in SIGNALS]
-                running[slot] = (cell, launch(_command(cell, live, slot, broken + 1, parallel), output), output)
+                running[slot] = (cell, launch(_command(cell, live, slot, broken + 1, parallel, commit), output), output)
                 for number, handler in old:
                     signal.signal(number, handler)
                 if got:
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py
index e76f975987..fda4585a81 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py
@@ -4,6 +4,7 @@ import fcntl
 import json
 import os
 import signal
+import subprocess
 import threading
 
 import freeze
@@ -21,12 +22,14 @@ class Made:
         self.runs, self.outcomes = tmp_path / "runs", list(outcomes)
         self.launched, self.judged, self.waits, self.running, self.most, self.clock = [], [], [], 0, 0, 0.0
         self.code, self.folders, self.ended, self.printed = 0, True, [], True
+        self.commits = []
 
     def launch(self, argv, stdout):
         def value(flag):
             return argv[argv.index(flag) + 1] if flag in argv else None
 
         cell = (value("--arm"), value("--job"), value("--patch"), int(value("--repeat")))
+        self.commits.append(value("--workflow-commit"))
         self.launched.append((*cell, int(value("--attempt")), int(value("--slot")), "--live" in argv))
         self.running += 1
         self.most = max(self.most, self.running)
@@ -347,3 +350,33 @@ def test_records_of_one_run_that_differ_stop_the_schedule_as_they_stop_the_score
     with pytest.raises(freeze.Refused, match="conflicting-records"):
         made.run("proof", live=False)
     assert not made.launched
+
+
+def _head():
+    argv = ["git", "rev-parse", "HEAD"]
+    return subprocess.run(argv, cwd=run.SUITE, capture_output=True, text=True, check=True).stdout.strip()
+
+
+@pytest.mark.parametrize("frozen_suite", [False, True])
+def test_every_job_of_a_set_gets_the_id_resolved_once(tmp_path, monkeypatch, frozen_suite):
+    if frozen_suite:
+        freeze.MANIFEST.write_text(json.dumps({"workflow_commit": _head(), "files": {}}))
+        monkeypatch.setattr(freeze, "verify", lambda: None)
+    made, real = Made(tmp_path), schedule.run
+
+    def through(name, live, parallel, runs, lock, **more):
+        return real(name, live, parallel, made.runs, lock, launch=made.launch, judge=made.judge, **more)
+
+    monkeypatch.setattr(schedule, "run", through)
+    made.runs.mkdir()
+    named = [] if frozen_suite else ["--workflow-commit", "HEAD"]
+    assert run.main(["schedule", "--set", "calibration", *named]) == 0
+    assert len(made.commits) == 9 and set(made.commits) == {_head()}
+
+
+def test_a_set_of_a_frozen_suite_refuses_another_commit(tmp_path, monkeypatch, capsys):
+    freeze.MANIFEST.write_text(json.dumps({"workflow_commit": "f" * 40, "files": {}}))
+    monkeypatch.setattr(freeze, "verify", lambda: None)
+    monkeypatch.setattr(schedule, "run", lambda *args, **more: pytest.fail("no set may start"))
+    assert run.main(["schedule", "--set", "calibration", "--workflow-commit", "HEAD"]) == 2
+    assert "another commit" in capsys.readouterr().err
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t2-red.md b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t2-red.md
new file mode 100644
index 0000000000..8b855463b9
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t2-red.md
@@ -0,0 +1,59 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py -q -p no:cacheprovider
+exit code: 1
+result: fail
+complete: yes
+summary: kind=pytest kept=52 of=53 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t2-red-20261227T203248Z-3b82306e.log sha256=3b82306e827396d6adb41d051da9f35ac0db1f7b541fbc32a71ff5e0e811556b bytes=3643 lines=53 redactions=0
+@@ raw 2-53 sha256=866c515ef58f462e7a287df66696a963a687b49c3fd1d1b6628dc070bf3c056e
+=================================== FAILURES ===================================
+___________ test_every_job_of_a_set_gets_the_id_resolved_once[False] ___________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:373: in test_every_job_of_a_set_gets_the_id_resolved_once
+    assert run.main(["schedule", "--set", "calibration", *named]) == 0
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/run.py:631: in main
+    args = parser.parse_args(argv)
+           ^^^^^^^^^^^^^^^^^^^^^^^
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
+    self.error(msg)
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
+    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
+    _sys.exit(status)
+E   SystemExit: 2
+----------------------------- Captured stderr call -----------------------------
+usage: run.py [-h] {job,schedule,known-good,baseline} ...
+run.py: error: unrecognized arguments: --workflow-commit HEAD
+___________ test_every_job_of_a_set_gets_the_id_resolved_once[True] ____________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:374: in test_every_job_of_a_set_gets_the_id_resolved_once
+    assert len(made.commits) == 9 and set(made.commits) == {_head()}
+E   AssertionError: assert (9 == 9 and {None} == {'c9c88e8b7e1...a314aa6fffe7'}
+E    +  where 9 = len([None, None, None, None, None, None, ...])
+E    +    where [None, None, None, None, None, None, ...] = <test_schedule.Made object at 0x71629906c710>.commits
+E     
+E     Extra items in the left set:
+E     None
+E     Extra items in the right set:
+E     'c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7'
+E     Use -v to get more diff)
+_____________ test_a_set_of_a_frozen_suite_refuses_another_commit ______________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:381: in test_a_set_of_a_frozen_suite_refuses_another_commit
+    assert run.main(["schedule", "--set", "calibration", "--workflow-commit", "HEAD"]) == 2
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/run.py:631: in main
+    args = parser.parse_args(argv)
+           ^^^^^^^^^^^^^^^^^^^^^^^
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
+    self.error(msg)
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
+    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
+    _sys.exit(status)
+E   SystemExit: 2
+----------------------------- Captured stderr call -----------------------------
+usage: run.py [-h] {job,schedule,known-good,baseline} ...
+run.py: error: unrecognized arguments: --workflow-commit HEAD
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_every_job_of_a_set_gets_the_id_resolved_once[False]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_every_job_of_a_set_gets_the_id_resolved_once[True]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_set_of_a_frozen_suite_refuses_another_commit
+3 failed, 35 passed in 12.01s
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t2-test.md b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t2-test.md
new file mode 100644
index 0000000000..292114b59d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t2-test.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=2 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t2-test-20261227T203305Z-6b545809.log sha256=6b545809724132a8346b033a3e4c50000ec6336f6f34e2f4effe01b1e0506618 bytes=100 lines=2 redactions=0
+@@ raw 2-2 sha256=a5375d20ba2effdd1fcfe7dbc21c11115bab3af39995cd6698a4d8184dafda48
+59 passed in 16.13s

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
