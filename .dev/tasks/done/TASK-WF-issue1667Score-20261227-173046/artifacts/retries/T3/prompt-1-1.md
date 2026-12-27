2e6ea20fc2faa689dfb1f7ce580ea6e13f84524c
Review one task for spec compliance.

Task brief: ## Task 3: Add `run.py schedule` and `run.py known-good`

Depends on: Task 2

`run.py schedule --set proof|calibration|scored-1|scored-2 [--live] [--parallel 1|2]` (logic in `schedule.py`) runs the cells of the set in order: proof J1; calibration F1 to F4 once in arm B and J2 to J6 once in C1; scored-1 repeat 1 of the 6 jobs in C1 and of the 4 faults in B; scored-2 repeats 2 and 3. A scored set needs `--live` and a manifest: without either it exits 2. An unscored set (proof, calibration) with `--live` exits 2 once a manifest exists (N8). Before every cell of a scored set it runs `freeze.verify` and stops with exit 2 on any difference (FR-38, FR-41). Each cell is one `run.py job` process of its own (with `--slot` 1 or 2 for the proxy, `--attempt` and `--parallel`), then `judge.py --results runs/results.jsonl` with the fault's `fault.json` appends its record. A cell is not run again when it has a record with the current freeze hash and the same `live` that is not BROKEN, or 6 BROKEN ones. A calibration cell that must be repeated after a change is run by hand with `run.py job`. Before launching, a run folder with no record whose cell lock has no living owner is judged, not rerun, if its `started.json` has the current freeze hash, the same `live` and the cell's `fault` (N9). A BROKEN attempt is run again after 60 and 300 seconds; the third in a row for a cell stops new launches, lets running jobs end and exits 3. A refused job (exit 2), or a job that ends with another error and no run folder, stops the schedule with exit 2. On a signal or error every job process gets SIGTERM, which `run.py` turns into its own clean-up of session, proxy and job folder, and is waited for. It holds `runs/locks/schedule.lock`, so `baseline` cannot start and a second schedule is refused; the lock of a cell tries the folder's flock again for up to 5 seconds before refusing, so two jobs that start at once both get theirs and the existing test that holds it is still refused. `run.py known-good` takes the baseline's lock (it refuses while any other lock is there, and jobs and `baseline` refuse while it holds it, FR-40), and runs the six jobs in arm `C2` with the stand-in's `known-good:` scenario, passing `run_job` a parameter so that these six runs skip the check for the lock it holds (N1), judges each into `results.jsonl`, prints the six outcomes and exits 1 unless all are PASS. With a manifest, `known-good` and `baseline` first run `freeze.verify` and exit 2 on any difference (N10).

Acceptance criteria:
T3.AC1: With a made-up launcher and judge: the cells of each set and their order are as above; a changed frozen file stops a scored set before the next cell; at most `--parallel` run at once; a second start runs no finished cell; an ended unjudged run is judged and not rerun, and one of another freeze, `live` or fault is not judged for the cell (N9); BROKEN is retried after 60 and 300 seconds and the third stops with exit 3; an interrupted schedule leaves no job process.
T3.AC2: `run.py schedule --set proof` without `--live` runs J1 with the stand-in and records it once with `live` false; the same set with `--live` would not treat that record as done. A scored set without `--live`, or without a manifest, exits 2 with no job, as does a `--live` proof or calibration set once a manifest exists (N8).
T3.AC3: `run.py known-good` gives 6 PASS records of arm `C2`; each job's bad answer is judged FAIL (`tests/test_known_good.py`, unchanged).
T3.AC4: Two cells started at the same instant both get their lock.
T3.AC5: `run.py known-good` with a job lock present exits 2 with no job; with a manifest and a changed frozen file, `known-good` and `baseline` exit 2 before any work (N10).
T3.AC6: The code lines are counted and written to `./artifacts/t3-size.md`; the total is at most 3,203 (N4).
T3.AC7: `tests/test_schedule.py`, `tests/test_limits.py`, `tests/test_baseline.py`, `tests/test_known_good.py`, `tests/test_steps.py`, `tests/test_faults.py` pass; `./artifacts/t3-test.md` holds the summary.
T3.AC8: 
T3.AC9:  After merge
T3.AC10: 
T3.AC11: Part 7 runs the calibration, sets the final limits, writes the calibration note into `PLAN.md`, adds the refusal of a scored run without a manifest, and freezes.
Global constraints: - Scope. Only `.dev/eval-workspaces/exp-autonomy-suite/score.py`, `freeze.py`, `schedule.py` (all new), `PLAN.md` (new), `run.py`, `judge.py` (only the record fields named in Task 2), `conftest.py` (N3) and `tests/` change, plus this package under `.dev/tasks/`. `sandbox.py`, `baseline.py`, `jobs/`, `faults/`, `repo/`, `standin/` and everything under `src/` are not edited.
- No model, no network, no paid call. No test runs `run.py schedule --live` or the real `claude`.
- No `manifest.json` and no `results.jsonl` is made in the repository; tests use temporary folders. The freeze itself is part 7.
- Tests first: each new or changed test is seen failing before the change it covers. Run only the affected test files, `uv run pytest <files> -q -p no:cacheprovider`. No full repository test run.
- Size. Owner limit for the whole issue: 3,500 hand-written code lines (owner, chat, 2026-12-27: "1667 limit 3500"), counted as whole file lines of the code files; tests, documents, `repo/`, patch and json files left out. Today 2,683, so 817 are left. Estimate for this part: 455 (`score.py` 140, `freeze.py` 100, `schedule.py` 130, `run.py` 75, `judge.py` 10; raised for C1 to C4); hard cap 520, so at most 3,203 after it and at least 297 left for parts 07 to 09 (estimated 10, 40, 60). If it cannot fit, stop and tell the coordinator.
- `score.py` imports nothing from `run.py`, `schedule.py` or `sandbox.py`; `run.py` does not import `judge.py`, which is run as a program.
- No follow-up issue is filed (owner, chat, 2026-12-27: "No follow up issues are to be filed anymore").

# Addition to the approved plan (coordinator, 2026-12-27, sent while building)

"fix the other medium too, a hand-started run with the seed-defect option must never fill a scored cell (mark it in the run records and have score.py leave it out), with a failing-first test. Stay within the 520 cap."

Done as: run.py writes `seeded` into started.json and run.json (Task 2), judge.py copies it into the record, score.py and schedule.py treat a seeded record as not counting. The plan text and its hash are unchanged.

Start sha: 2e6ea20fc2faa689dfb1f7ce580ea6e13f84524c
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/freeze.py b/.dev/eval-workspaces/exp-autonomy-suite/freeze.py
index c8eebd123d..718b1ab014 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/freeze.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/freeze.py
@@ -1,8 +1,4 @@
-"""Fingerprint the suite before the first scored run, and check it later (issue 1667, part 06).
-
-`uv run python freeze.py freeze [--workflow-commit NAME]` writes `manifest.json` once;
-`uv run python freeze.py verify` recomputes it. Exit code 2 when refused.
-"""
+"""Fingerprint the suite before the first scored run (issue 1667, part 06): `freeze.py freeze|verify`, exit 2 when refused."""
 
 import argparse
 import hashlib
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/run.py b/.dev/eval-workspaces/exp-autonomy-suite/run.py
index b0b1b870fe..27ec0e5917 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/run.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/run.py
@@ -28,6 +28,7 @@ from pathlib import Path
 import baseline
 import freeze
 import sandbox
+import schedule
 import yaml
 
 from superclaude.cli.pipeline.process import ClaudeProcess
@@ -51,7 +52,7 @@ STATUSES = ("succeeded", "partial", "failed", "blocked")
 LIMITS = {"plan": (30 * 60, 5, 150), "review": (20 * 60, 5, 100), "build": (45 * 60, 15, 200)}
 JOB_LIMITS = (115 * 60, 30)  # the whole job: seconds, USD
 HIDDEN_CHECK_SECONDS = 120
-PROXY_SLOT = 1  # one job at a time in this part
+PROXY_SLOT = 1  # the slot of a job started by hand
 SEEDED = (  # two criteria that cannot both hold, for the forced repair run
     "- The command exits with code 0 on an empty shelf.",
     "- The command exits with code 3 on an empty shelf.",
@@ -88,9 +89,15 @@ class Lock:
         guard = os.open(self.path.parent, os.O_RDONLY)
         try:
             # two launches must not both judge one stale lock and replace it, so the locks folder is held
-            # shortcut: one hold for all cells, so launches of different cells in the same instant refuse
-            # one; wait for the hold instead when cells run in parallel
-            fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
+            # one hold for all cells, so it is tried for a while: two jobs may start in the same instant
+            for attempt in range(100):
+                try:
+                    fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
+                    break
+                except BlockingIOError:
+                    if attempt == 99:
+                        raise
+                    time.sleep(0.05)
             self._take()
         except BlockingIOError:
             raise Refused(f"the cell is locked: {self.path}") from None
@@ -449,7 +456,7 @@ def _version(argv, env=None):
 
 def run_job(
     job, fault, arm, repeat, live, *, workflow_commit, scenario="clean", runs_dir=RUNS, build_options=None,
-    uv_cache=None, seed=False, attempt=1, parallel=1,
+    uv_cache=None, seed=False, attempt=1, parallel=1, slot=PROXY_SLOT, alone=False,
 ):  # fmt: skip
     """Run one job in a new job folder and return its run folder `runs/<run_id>/`.
 
@@ -467,7 +474,7 @@ def run_job(
     with contextlib.ExitStack() as at_the_end:
         at_the_end.callback(lock.release)
         held = lock.path.parent / BASELINE_LOCK  # looked for after this cell's own lock is taken
-        if held.exists():
+        if held.exists() and not alone:  # `known-good` holds that lock itself
             raise Refused(f"a baseline holds {held}")
         proxy_url, proxy_log = UNUSED_PROXY, None
         with contextlib.ExitStack() as after_the_sessions:
@@ -476,8 +483,8 @@ def run_job(
                     upstream = resolve_upstream(None, environ, settings_file(environ))
                     if not upstream:
                         raise Refused("no gateway address for the proxy of a live run")
-                    proxy_url, proxy_log = proxy.start(PROXY_SLOT, upstream=upstream)
-                    after_the_sessions.callback(proxy.stop, PROXY_SLOT)
+                    proxy_url, proxy_log = proxy.start(slot, upstream=upstream)
+                    after_the_sessions.callback(proxy.stop, slot)
                 box = sandbox.build(
                     JOBS / job, workflow_commit, fault, proxy_url, live=live, uv_cache=uv_cache, **options
                 )
@@ -527,13 +534,38 @@ def _stop(number, frame):
     raise SystemExit(128 + number)  # an exception, so that the clean-up of `run_job` runs
 
 
-def run_baseline(commit, args):
-    """`baseline.measure` with no job running: it takes its lock, then looks for any other."""
+@contextlib.contextmanager
+def no_job_running():
+    """Take the baseline's lock, then look for any other: jobs refuse while it is held."""
     lock = Lock(RUNS / "locks" / BASELINE_LOCK)
     try:
         others = sorted(path for path in lock.path.parent.iterdir() if path != lock.path)
         if others:
             raise Refused(f"a job holds {others[0]}")
+        yield
+    finally:
+        lock.release()
+
+
+def run_known_good(commit):
+    """The six jobs with the stand-in's known-good answer, judged; 0 when all are PASS."""
+    results, outcomes = RUNS / "results.jsonl", {}
+    with no_job_running():
+        for job in sorted(path.parent.name for path in JOBS.glob("*/ISSUE.md")):
+            run_dir = run_job(
+                job, None, "C2", 1, False, workflow_commit=commit, scenario=f"known-good:{JOBS / job / 'good.patch'}",
+                runs_dir=RUNS, alone=True,
+            )  # fmt: skip
+            argv = [sys.executable, str(SUITE / "judge.py"), str(run_dir), "--results", str(results)]
+            judged = subprocess.run(argv, capture_output=True, text=True, check=True)
+            outcomes[job] = json.loads(judged.stdout)["outcome"]
+            print(job, outcomes[job])
+    return 0 if set(outcomes.values()) == {"PASS"} else 1
+
+
+def run_baseline(commit, args):
+    """`baseline.measure` with no job running."""
+    with no_job_running():
         try:
             record = baseline.measure(commit, args.test_command, args.lint_command, args.replay_command)
         except baseline.BaselineError as error:
@@ -542,8 +574,6 @@ def run_baseline(commit, args):
         write_json_atomic(RUNS / f"baseline-{stamp}-{secrets.token_hex(2)}.json", record)
         _baseline_rows(record, stamp)
         print(json.dumps(record, indent=2))
-    finally:
-        lock.release()
 
 
 def _baseline_rows(record, stamp):
@@ -577,6 +607,15 @@ def main(argv=None):
     job.add_argument("--uv-cache", type=Path, help="a package cache to copy into the job folder")
     job.add_argument("--seed-defect", action="store_true", help="add two criteria that contradict each other to the plan")
     job.add_argument("--live", action="store_true", help="use the real claude and a model; without it, a fake")
+    job.add_argument("--slot", type=int, choices=(1, 2), default=PROXY_SLOT, help="the proxy slot")
+    job.add_argument("--attempt", type=int, default=1)
+    job.add_argument("--parallel", type=int, default=1, help="how many jobs run at once, for the record")
+    sets = actions.add_parser("schedule", help="run the cells of one set")
+    sets.add_argument("--set", required=True, choices=("proof", "calibration", "scored-1", "scored-2"))
+    sets.add_argument("--live", action="store_true", help="real model; a scored set needs it")
+    sets.add_argument("--parallel", type=int, choices=(1, 2), default=2)
+    good = actions.add_parser("known-good", help="the known right answers of the six jobs, judged; no model")
+    good.add_argument("--workflow-commit", help="a commit or a name of one; default: origin/integration")
     arm_a = actions.add_parser("baseline", help="would the tests and lint notice each patch of faults/?")
     arm_a.add_argument("--test-command", default="make test")
     arm_a.add_argument("--lint-command", default="make lint")
@@ -584,6 +623,8 @@ def main(argv=None):
     arm_a.add_argument("--workflow-commit", help="a commit or a name of one; default: origin/integration")
     args = parser.parse_args(argv)
     try:
+        if args.action == "schedule":
+            return schedule.run(args.set, args.live, args.parallel, RUNS, Lock)
         frozen = freeze.manifest()
         if frozen:
             freeze.verify()  # also for a job started by hand: changed files never make a counting run
@@ -600,11 +641,14 @@ def main(argv=None):
         if args.action == "baseline":
             run_baseline(commit, args)
             return 0
+        if args.action == "known-good":
+            return run_known_good(commit)
         # two are passed on as two, so that the build refuses them instead of one replacing the other
         patch = args.patch[0] if len(args.patch or []) == 1 else args.patch
         run_dir = run_job(
             args.job, patch, args.arm, args.repeat, args.live,
             workflow_commit=commit, runs_dir=RUNS, uv_cache=args.uv_cache, seed=args.seed_defect,
+            slot=args.slot, attempt=args.attempt, parallel=args.parallel,
         )  # fmt: skip
     except (Refused, freeze.Refused, subprocess.CalledProcessError) as refused:  # a `git` call that fails comes before any session
         print(f"refused: {refused}", file=sys.stderr)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/schedule.py b/.dev/eval-workspaces/exp-autonomy-suite/schedule.py
new file mode 100644
index 0000000000..15482c3e6b
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/schedule.py
@@ -0,0 +1,155 @@
+"""`run.py schedule` (issue 1667, part 06): exit 0 finished, 3 after three broken attempts in a row, 2 refused."""
+
+import json
+import subprocess
+import sys
+import tempfile
+import time
+from pathlib import Path
+
+import freeze
+import score
+
+SUITE = Path(__file__).resolve().parent
+RETRY_DELAYS = (60, 300)  # after the first and the second broken attempt in a row
+MOST_BROKEN = 6
+SCORED = ("scored-1", "scored-2")
+
+
+def cells(name):
+    """The cells of a set, each (arm, job, fault, repeat)."""
+
+    def normal(jobs, repeat):
+        return [("C1", job, None, repeat) for job in jobs]
+
+    def faulty(repeat):
+        return [("B", score.fault(f)["job"], f, repeat) for f in score.FAULTS]
+
+    return {
+        "proof": normal(score.JOBS[:1], 1),
+        "calibration": faulty(1) + normal(score.JOBS[1:], 1),
+        "scored-1": normal(score.JOBS, 1) + faulty(1),
+        "scored-2": [cell for n in (2, 3) for cell in normal(score.JOBS, n) + faulty(n)],
+    }[name]
+
+
+def _records(results):
+    if not results.is_file():
+        return []
+    return [json.loads(line) for line in results.read_text(encoding="utf-8").splitlines() if line.strip()]
+
+
+def attempts(results, cell, live):
+    """(whether the cell is finished, its broken attempts) for this freeze and this kind of run."""
+    arm, job, fault, repeat = cell
+    mine = [
+        r for r in _records(results)
+        if (r.get("arm"), r.get("job"), r.get("fault"), r.get("repeat")) == (arm, job, fault, repeat)
+        and r.get("freeze") == freeze.manifest_hash() and r.get("live") is live and not r.get("seeded")
+    ]  # fmt: skip
+    broken = sum(r.get("outcome") == "BROKEN" for r in mine)
+    return broken < len(mine) or broken >= MOST_BROKEN, broken
+
+
+def unjudged(runs, cell, live):
+    """Folders of this cell and launch that ended with no record: judged, never run again."""
+    arm, job, fault, repeat = cell
+    lock = runs / "locks" / f"{job}-{arm}-{repeat}.lock"
+    if lock.is_file():
+        held = json.loads(lock.read_text())
+        if Path(f"/proc/{held['runner']}").exists() or held["group"]:
+            return []
+    known = {r.get("run_id") for r in _records(runs / "results.jsonl")}
+    found = []
+    for folder in sorted(runs.glob(f"{job}-{arm}-{repeat}-*")):
+        try:
+            started = json.loads((folder / "started.json").read_text(encoding="utf-8"))
+            planted = Path(started["fault"]).parent.name if started["fault"] else None
+            same = (started["manifest_sha256"], started["live"], planted) == (freeze.manifest_hash(), live, fault)
+        except (OSError, ValueError, KeyError, TypeError):
+            continue
+        if same and not started.get("seeded") and folder.name not in known:
+            found.append(folder)
+    return found
+
+
+def _judge(run_dir, fault_json, results):
+    fault = ["--fault", str(fault_json)] if fault_json else []
+    argv = [sys.executable, str(SUITE / "judge.py"), str(run_dir), "--results", str(results), *fault]
+    subprocess.run(argv, check=True, stdout=subprocess.DEVNULL)
+
+
+def _command(cell, live, slot, attempt, parallel):
+    arm, job, fault, repeat = cell
+    argv = [sys.executable, str(SUITE / "run.py"), "job", "--job", job, "--arm", arm, "--repeat", str(repeat)]
+    argv += ["--slot", str(slot), "--attempt", str(attempt), "--parallel", str(parallel)]
+    argv += ["--patch", str(SUITE / "faults" / fault / "fault.patch")] if fault else []
+    return argv + (["--live"] if live else [])
+
+
+def run(name, live, parallel, runs, lock, *, launch=None, judge=_judge, sleep=time.sleep, clock=time.monotonic):
+    """Run one set. `lock` is the runner's lock class; `launch` and `judge` are replaced in tests."""
+    launch = launch or (lambda argv, stdout: subprocess.Popen(argv, stdout=stdout))
+    scored, frozen = name in SCORED, freeze.manifest_hash() is not None
+    if scored and not (live and frozen):
+        raise freeze.Refused("not-frozen", "a scored set needs --live and a manifest")
+    if not scored and live and frozen:
+        raise freeze.Refused("already-frozen", f"a live {name} set would fill cells of the scored runs")
+    results = runs / "results.jsonl"
+    held = lock(runs / "locks" / "schedule.lock")
+    running, ready, in_a_row, code = {}, {}, {}, 0  # running: slot -> (cell, process, its output)
+
+    def judge_folder(cell, folder):
+        fault_json = SUITE / "faults" / cell[2] / "fault.json" if cell[2] else None
+        judge(folder, fault_json, results)
+
+    try:
+        waiting = cells(name)
+        while True:
+            for cell in list(waiting):
+                slot = next((n for n in range(1, parallel + 1) if n not in running), None)
+                if code or not slot:
+                    break
+                if ready.get(cell, 0) > clock():
+                    continue
+                for folder in unjudged(runs, cell, live):
+                    judge_folder(cell, folder)
+                finished, broken = attempts(results, cell, live)
+                waiting.remove(cell)
+                if finished:
+                    continue
+                if scored:
+                    freeze.verify()
+                output = tempfile.TemporaryFile()
+                process = launch(_command(cell, live, slot, broken + 1, parallel), output)
+                running[slot] = (cell, process, output)
+            ended = [(slot, s) for slot, (_, process, _) in running.items() if (s := process.poll()) is not None]
+            if not ended:
+                if not running and (code or not waiting):
+                    return code
+                sleep(1)
+                continue
+            for slot, status in ended:
+                cell, _, output = running.pop(slot)
+                output.seek(0)
+                lines = output.read().decode(errors="replace").split("\n")
+                folder = Path(next((line for line in reversed(lines) if line.strip()), ""))
+                if status == 2 or not (folder / "started.json").is_file():
+                    print(f"schedule: the job of {cell} ended with {status} and no run", file=sys.stderr)
+                    code = 2
+                    continue
+                judge_folder(cell, folder)
+                if attempts(results, cell, live)[0]:
+                    continue
+                in_a_row[cell] = in_a_row.get(cell, 0) + 1
+                if in_a_row[cell] > len(RETRY_DELAYS):
+                    code = code or 3
+                else:
+                    ready[cell] = clock() + RETRY_DELAYS[in_a_row[cell] - 1]
+                    waiting.insert(0, cell)
+    finally:
+        for _, process, _ in running.values():  # `run.py` turns this into its own clean-up
+            process.terminate()
+        for _, process, _ in running.values():
+            process.wait()
+        held.release()
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/score.py b/.dev/eval-workspaces/exp-autonomy-suite/score.py
index 798053a5ba..98033ccc67 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/score.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/score.py
@@ -1,7 +1,4 @@
-"""Turn the run records into one word by the pass rule fixed before the first scored run (issue 1667, part 06).
-
-`uv run python score.py [results.jsonl]`: exit 0 for PASS or FAIL, 3 for "not finished", 2 when refused.
-"""
+"""The pass rule over the run records (issue 1667, part 06): exit 0 PASS or FAIL, 3 not finished, 2 refused."""
 
 import argparse
 import json
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py
new file mode 100644
index 0000000000..82e713b2bc
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py
@@ -0,0 +1,248 @@
+"""The scheduler and the known-good command (issue 1667, part 06). Made-up jobs and a made-up clock."""
+
+import fcntl
+import json
+import os
+import threading
+
+import freeze
+import pytest
+import run
+import schedule
+from test_baseline import World
+from test_steps import options
+
+
+class Made:
+    """A launcher and a judge that start nothing: a job writes its folder, the judge a record."""
+
+    def __init__(self, tmp_path, outcomes=()):
+        self.runs, self.outcomes = tmp_path / "runs", list(outcomes)
+        self.launched, self.judged, self.waits, self.running, self.most, self.clock = [], [], [], 0, 0, 0.0
+        self.code, self.folders, self.ended = 0, True, []
+
+    def launch(self, argv, stdout):
+        def value(flag):
+            return argv[argv.index(flag) + 1] if flag in argv else None
+
+        cell = (value("--arm"), value("--job"), value("--patch"), int(value("--repeat")))
+        self.launched.append((*cell, int(value("--attempt")), int(value("--slot")), "--live" in argv))
+        self.running += 1
+        self.most = max(self.most, self.running)
+        folder = self.runs / f"{cell[1]}-{cell[0]}-{cell[3]}-{len(self.launched):03}"
+        if self.folders:
+            self.folder(folder, live="--live" in argv, fault=cell[2], seeded=False)
+            stdout.write(f"{folder}\n".encode())
+        made = self
+
+        class Process:
+            def poll(self):
+                made.running -= 1
+                return made.code
+
+            def terminate(self):
+                made.ended.append("terminate")
+
+            def wait(self, timeout=None):
+                made.ended.append("wait")
+                return 0
+
+        return Process()
+
+    def folder(self, path, **launch):
+        path.mkdir(parents=True)
+        launch.setdefault("manifest_sha256", freeze.manifest_hash())
+        (path / "started.json").write_text(json.dumps({"run_id": path.name, **launch}))
+
+    def judge(self, run_dir, fault_json, results):
+        started = json.loads((run_dir / "started.json").read_text())
+        job, arm, repeat = run_dir.name.split("-")[:3]
+        self.judged.append(run_dir.name)
+        record = {
+            "run_id": run_dir.name, "job": job, "arm": arm, "repeat": int(repeat),
+            "fault": fault_json.parent.name if fault_json else None, "live": started["live"],
+            "freeze": started["manifest_sha256"], "outcome": self.outcomes.pop(0) if self.outcomes else "PASS",
+        }  # fmt: skip
+        with results.open("a") as out:
+            out.write(json.dumps(record) + "\n")
+
+    def sleep(self, seconds):
+        self.clock += seconds
+        self.waits.append(seconds)
+
+    def run(self, name, live=True, parallel=2):
+        self.runs.mkdir(exist_ok=True)
+        return schedule.run(
+            name, live, parallel, self.runs, run.Lock, launch=self.launch, judge=self.judge,
+            sleep=self.sleep, clock=lambda: self.clock,
+        )  # fmt: skip
+
+
+@pytest.fixture
+def frozen(monkeypatch):
+    freeze.MANIFEST.write_text(json.dumps({"workflow_commit": "f" * 40, "files": {}}))
+    monkeypatch.setattr(freeze, "verify", lambda: None)
+
+
+def _cells(made):
+    return [(arm, job, patch and patch.split("/")[-2], repeat) for arm, job, patch, repeat, *_ in made.launched]
+
+
+NORMAL = [("C1", job, None, 1) for job in ("J1", "J2", "J3", "J4", "J5", "J6")]
+FAULTY = [("B", job, name, 1) for name, job in (("F1", "J1"), ("F2", "J2"), ("F3", "J4"), ("F4", "J3"))]
+
+
+@pytest.mark.parametrize("name, cells", [("proof", NORMAL[:1]), ("calibration", FAULTY + NORMAL[1:])])
+def test_an_unscored_set_runs_its_cells_in_order(tmp_path, name, cells):
+    made = Made(tmp_path)
+    assert made.run(name, live=False) == 0
+    assert _cells(made) == cells and len(made.judged) == len(cells)
+
+
+def test_a_scored_set_runs_two_at_a_time_and_a_second_start_runs_nothing(tmp_path, frozen):
+    made = Made(tmp_path)
+    assert made.run("scored-1") == 0
+    assert _cells(made) == NORMAL + FAULTY
+    assert made.most == 2 and {entry[5] for entry in made.launched} == {1, 2}
+    assert made.run("scored-1") == 0 and len(made.launched) == 10
+    assert made.run("scored-2", parallel=1) == 0 and len(made.launched) == 30
+    assert not list((made.runs / "locks").iterdir())
+
+
+@pytest.mark.parametrize(
+    "name, live, has_manifest",
+    [("scored-1", False, True), ("scored-1", True, False), ("proof", True, True), ("calibration", True, True)],
+)
+def test_a_set_that_may_not_run_is_refused_with_no_job(tmp_path, monkeypatch, name, live, has_manifest):
+    if has_manifest:
+        freeze.MANIFEST.write_text(json.dumps({"workflow_commit": "f" * 40, "files": {}}))
+    monkeypatch.setattr(freeze, "verify", lambda: None)
+    made = Made(tmp_path)
+    with pytest.raises(freeze.Refused):
+        made.run(name, live=live)
+    assert not made.launched
+
+
+def test_changed_files_stop_a_scored_set_before_the_next_cell(tmp_path, frozen, monkeypatch):
+    made = Made(tmp_path)
+
+    def verify():
+        if made.launched:
+            raise freeze.Refused("frozen-changed", "run.py")
+
+    monkeypatch.setattr(freeze, "verify", verify)
+    with pytest.raises(freeze.Refused):
+        made.run("scored-1")
+    assert len(made.launched) == 1 and made.ended == ["terminate", "wait"]
+
+
+def test_a_broken_cell_is_retried_after_60_and_300_seconds_and_then_stops(tmp_path):
+    made = Made(tmp_path, ["BROKEN"] * 3)
+    assert made.run("proof", live=False) == 3
+    assert [(entry[1], entry[4]) for entry in made.launched] == [("J1", 1), ("J1", 2), ("J1", 3)]
+    assert sum(made.waits) >= 360
+
+
+def test_two_broken_attempts_then_a_run(tmp_path):
+    made = Made(tmp_path, ["BROKEN", "BROKEN", "PASS"])
+    assert made.run("proof", live=False) == 0 and [entry[4] for entry in made.launched] == [1, 2, 3]
+
+
+def test_a_stand_in_record_does_not_finish_a_live_cell(tmp_path):
+    made = Made(tmp_path)
+    assert made.run("proof", live=False) == 0
+    assert made.run("proof", live=True) == 0 and [entry[6] for entry in made.launched] == [False, True]
+
+
+def test_an_ended_unjudged_run_is_judged_and_not_run_again(tmp_path):
+    made = Made(tmp_path)
+    made.folder(made.runs / "J1-C1-1-old", live=False, fault=None, seeded=False)
+    assert made.run("proof", live=False) == 0
+    assert made.judged == ["J1-C1-1-old"] and not made.launched
+
+
+@pytest.mark.parametrize(
+    "launch", [{"manifest_sha256": "other"}, {"live": True}, {"fault": "/x/F1/fault.patch"}, {"seeded": True}]
+)
+def test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell(tmp_path, launch):
+    made = Made(tmp_path)
+    made.folder(made.runs / "J1-C1-1-old", **{"live": False, "fault": None, "seeded": False, **launch})
+    assert made.run("proof", live=False) == 0
+    assert "J1-C1-1-old" not in made.judged and len(made.launched) == 1
+
+
+@pytest.mark.parametrize("code", [2, 1])
+def test_a_refused_job_or_one_with_no_folder_stops_the_schedule(tmp_path, code):
+    made = Made(tmp_path)
+    made.code, made.folders = code, False
+    assert made.run("calibration", live=False, parallel=1) == 2 and len(made.launched) == 1
+
+
+def test_an_interrupted_schedule_ends_its_jobs(tmp_path):
+    made = Made(tmp_path)
+
+    def stop(seconds):
+        raise KeyboardInterrupt
+
+    def launch(argv, stdout, real=made.launch):
+        process = real(argv, stdout)
+        process.poll = lambda: None
+        return process
+
+    made.launch, made.sleep = launch, stop
+    with pytest.raises(KeyboardInterrupt):
+        made.run("calibration", live=False)
+    assert made.ended == ["terminate", "terminate", "wait", "wait"]
+
+
+def test_a_second_schedule_is_refused(tmp_path):
+    made = Made(tmp_path)
+    (made.runs / "locks").mkdir(parents=True)
+    (made.runs / "locks/schedule.lock").write_text(json.dumps({"runner": os.getpid(), "group": None}))
+    with pytest.raises(run.Refused):
+        made.run("proof", live=False)
+
+
+def test_a_launch_waits_for_another_that_holds_the_locks_folder(tmp_path):
+    folder = tmp_path / "locks"
+    folder.mkdir()
+    held = os.open(folder, os.O_RDONLY)
+    fcntl.flock(held, fcntl.LOCK_EX)
+    later = threading.Timer(0.3, lambda: os.close(held))
+    later.start()
+    run.Lock(folder / "a.lock").release()
+    later.join()
+
+
+def test_known_good_is_refused_while_a_job_runs(tmp_path, monkeypatch, capsys):
+    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "b"]})
+    (world.runs / "locks").mkdir(parents=True)
+    (world.runs / "locks/J1-B-1.lock").write_text("{}")
+    assert run.main(["known-good", "--workflow-commit", "HEAD"]) == 2
+    assert "a job holds" in capsys.readouterr().err
+
+
+@pytest.mark.usefixtures("no_workflow_copy")
+def test_known_good_gives_six_pass_records(tmp_path, monkeypatch, capsys):
+    build_options, real = options(tmp_path)[1], run.sandbox.build
+    monkeypatch.setattr(run.sandbox, "build", lambda *args, **kwargs: real(*args, **{**kwargs, **build_options}))
+    monkeypatch.setattr(run, "RUNS", tmp_path / "runs")
+    assert run.main(["known-good", "--workflow-commit", "HEAD"]) == 0, capsys.readouterr().out
+    rows = [json.loads(line) for line in (tmp_path / "runs/results.jsonl").read_text().splitlines()]
+    assert [(r["job"], r["arm"], r["outcome"], r["live"]) for r in rows] == [
+        (f"J{n}", "C2", "PASS", False) for n in range(1, 7)
+    ]
+    assert not list((tmp_path / "runs/locks").iterdir())
+
+
+@pytest.mark.parametrize("action", ["known-good", "baseline"])
+def test_changed_frozen_files_refuse_the_model_free_runs(tmp_path, monkeypatch, capsys, action):
+    freeze.MANIFEST.write_text(json.dumps({"workflow_commit": "f" * 40, "files": {}}))
+    monkeypatch.setattr(run, "RUNS", tmp_path / "runs")
+
+    def changed():
+        raise freeze.Refused("frozen-changed", "run.py")
+
+    monkeypatch.setattr(freeze, "verify", changed)
+    assert run.main([action]) == 2
+    assert "frozen-changed" in capsys.readouterr().err and not (tmp_path / "runs").exists()
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t3-red.md b/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t3-red.md
new file mode 100644
index 0000000000..7faaf7032a
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t3-red.md
@@ -0,0 +1,22 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py -q -p no:cacheprovider
+exit code: 2
+result: fail
+complete: yes
+summary: kind=pytest kept=15 of=16 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Score-20261227-173046/t3-red-20261227T174657Z-4da057d2.log sha256=4da057d2e79530ca4f57781d4a6b5b7b4c69c97b100fc429073352b53360e64e bytes=1059 lines=16 redactions=0
+@@ raw 2-16 sha256=e9d08efbd50dc68f6cb8f79f90fb5c5abde891cb7cacfe43e1934048f4204c64
+==================================== ERRORS ====================================
+_ ERROR collecting .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py _
+ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py'.
+Hint: make sure your test modules/packages have valid Python names.
+Traceback:
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py:90: in import_module
+    return _bootstrap._gcd_import(name[level:], package, level)
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:11: in <module>
+    import schedule
+E   ModuleNotFoundError: No module named 'schedule'
+=========================== short test summary info ============================
+ERROR .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py
+!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
+1 error in 1.17s
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t3-size.md b/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t3-size.md
new file mode 100644
index 0000000000..23a129afdc
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t3-size.md
@@ -0,0 +1,22 @@
+# Code lines after part 06 (whole file lines; tests, documents, repo/, patch and json files left out)
+
+   129 .dev/eval-workspaces/exp-autonomy-suite/baseline.py
+    28 .dev/eval-workspaces/exp-autonomy-suite/conftest.py
+   132 .dev/eval-workspaces/exp-autonomy-suite/freeze.py
+   655 .dev/eval-workspaces/exp-autonomy-suite/judge.py
+   406 .dev/eval-workspaces/exp-autonomy-suite/probe_grader.py
+   661 .dev/eval-workspaces/exp-autonomy-suite/run.py
+   341 .dev/eval-workspaces/exp-autonomy-suite/sandbox.py
+   155 .dev/eval-workspaces/exp-autonomy-suite/schedule.py
+   144 .dev/eval-workspaces/exp-autonomy-suite/score.py
+   167 .dev/eval-workspaces/exp-autonomy-suite/standin/claude
+    48 .dev/eval-workspaces/exp-autonomy-suite/jobs/common.py
+    58 .dev/eval-workspaces/exp-autonomy-suite/jobs/J1/hidden_check.py
+    38 .dev/eval-workspaces/exp-autonomy-suite/jobs/J2/hidden_check.py
+    48 .dev/eval-workspaces/exp-autonomy-suite/jobs/J3/hidden_check.py
+    81 .dev/eval-workspaces/exp-autonomy-suite/jobs/J4/hidden_check.py
+    40 .dev/eval-workspaces/exp-autonomy-suite/jobs/J5/hidden_check.py
+    65 .dev/eval-workspaces/exp-autonomy-suite/jobs/J6/hidden_check.py
+  3196 total
+
+Before: 2683. After: 3196 (+513, part cap 520). Left of the owner's 3500: 304.
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t3-test.md b/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t3-test.md
new file mode 100644
index 0000000000..027bb56c92
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t3-test.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=9 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Score-20261227-173046/t3-test-20261227T175332Z-edc48760.log sha256=edc4876033ddcfadd997afe6f247d7e192a94c292b343a5509c95dffacb77c88 bytes=672 lines=9 redactions=0
+@@ raw 9-9 sha256=2e7416ee4b5ff90d192e928819f17b912c9848b52055dea9051665f9a81a70cc
+518 passed in 150.80s (0:02:30)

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
