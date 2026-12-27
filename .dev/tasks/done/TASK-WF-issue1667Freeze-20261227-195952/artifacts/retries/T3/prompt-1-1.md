7c0ca41b3fa3c2a5451047e9230d9c1c54b6b895
Review one task for spec compliance.

Task brief: ## Task 3: Cap the money and stop at the first broken run

Depends on: Task 2

A live job needs `--cap-usd <n>`, a finite number above 0, and so does a live set, which passes it to every job; there is no default. There is one check, in the job itself, so a hand-started job and a scheduled one are held to the same rule and no money is counted twice. Just before its first session, and under one file lock on `runs/` so that two jobs cannot both pass, a live job adds up the counted money, is refused (exit 4) unless that plus the job's money limit (`JOB_LIMITS`, 30 USD today, followed if that limit is ever raised) fits under the cap, and writes `started.json` before the lock is let go. Counted money: every run folder under `runs/` whose `started.json` has the field `manifest_sha256` with the current value (before the freeze: none, so all of part 7) and `live` true. Part 1's folders have no such field in `started.json`; their 15.65 USD were spent under an earlier go and are not counted. A folder with a `run.json` counts each step's reported cost, or that step's own money limit when none was reported; a folder without `run.json` (running or crashed) counts the job limit. A scheduled job that exits 4 makes the set start nothing more, let the running job end and exit 4. The schedule no longer retries: at the first BROKEN record it starts nothing more, lets the running job end and exits 3; starting the set again is a new go and runs that cell again (at most 6 broken attempts per cell, as before). This replaces the specification's two retries after 60 and 300 seconds for every set, scored ones included; `PLAN.md` says so. The two commands of `PROOF.md` gain `--cap-usd`.

Acceptance criteria:
T3.AC1: A live job or set without `--cap-usd`, or with `nan`, `inf` or a number not above 0, exits 2 with no session.
T3.AC2: With counted money above the cap less the job limit, a job exits 4 before any session and writes no `started.json`; a folder with no `run.json` counts the job limit, an unreported step its own limit; folders of another freeze, stand-in folders and part 1's folders count nothing.
T3.AC3: Two jobs that check at once cannot both pass when only one fits.
T3.AC4: A set whose job exits 4 starts no further job and exits 4.
T3.AC5: After one BROKEN record the set starts no further job and exits 3; no job is launched again in the same start.
T3.AC6: The changed tests are `tests/test_schedule.py` (retry tests become stop tests), `tests/test_limits.py` and `tests/test_proof_note.py` (its live command gains a cap); they pass, and `./artifacts/t3-test.md` holds the summary.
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
Start sha: 7c0ca41b3fa3c2a5451047e9230d9c1c54b6b895
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/PLAN.md b/.dev/eval-workspaces/exp-autonomy-suite/PLAN.md
index 1938fd3752..1192e2db4e 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/PLAN.md
+++ b/.dev/eval-workspaces/exp-autonomy-suite/PLAN.md
@@ -34,6 +34,8 @@ What the words mean:
 
 ## Limits
 
+Money: every live job and set is given a total cap (`--cap-usd`); a job starts only while the money already counted plus its own limit fits under it. At the first BROKEN attempt a set starts nothing more and waits for a new go. This replaces the specification's two retries after 60 and 300 seconds, for scored sets too.
+
 A step ends at 30 minutes (plan), 20 minutes (review) or 45 minutes (build); a job at 115 minutes and 30 USD. A step also ends at 5 USD and 150 turns (plan), 5 USD and 100 turns (review) or 15 USD and 200 turns (build). The hidden check of a job ends at 120 seconds, and running out of time fails the run, though no single check then counts as failed. Inside a hidden check each shelf command ends at 20 seconds, and in arm A each command ends at 60 minutes. The limits are set in `run.py`.
 
 ## Differences from live use
@@ -44,4 +46,6 @@ In arm A every clone, clean and faulty, runs `make sync-dev` first, as CI does:
 
 ## What the numbers can and cannot show
 
+The result must state that isolation detects a session that leaves its job folder and does not prevent it (FR-18).
+
 They show whether these four faults are caught by whole jobs, on these six small jobs, at this workflow commit. They do not show how often a fault of another kind is caught, how the workflow does on a large repository, or anything about another model or a later commit. Three repeats give no useful error bar.
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/PROOF.md b/.dev/eval-workspaces/exp-autonomy-suite/PROOF.md
index 266dd1524e..8dd5c87f4c 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/PROOF.md
+++ b/.dev/eval-workspaces/exp-autonomy-suite/PROOF.md
@@ -10,8 +10,8 @@ Risks: a job is watched, not walled in. The session runs as this user and no per
 
 Start each from the repository root, one after the other and never at the same time (they share one lock, `runs/locks/J1-B-1.lock`; the second launch would be refused with exit code 2). Nobody but the coordinator or the owner starts them.
 
-1. The J1 proof run: `uv run python .dev/eval-workspaces/exp-autonomy-suite/run.py job --job J1 --live`
-2. The forced repair run: `uv run python .dev/eval-workspaces/exp-autonomy-suite/run.py job --job J1 --live --seed-defect`
+1. The J1 proof run: `uv run python .dev/eval-workspaces/exp-autonomy-suite/run.py job --job J1 --live --cap-usd 30`
+2. The forced repair run: `uv run python .dev/eval-workspaces/exp-autonomy-suite/run.py job --job J1 --live --seed-defect --cap-usd 60`
 
 Ceiling of each run: 30 USD and 115 minutes (plan 30 minutes and 5 USD, each review 20 minutes and 5 USD, build 45 minutes and 15 USD). The command prints the run folder and exits 0 when the run finished, whatever the job's outcome; exit code 2 means it was refused before any session started, and nothing was spent. Any other exit code (an error message with a traceback) can come after the sessions ran: then read `run.json` in the newest run folder for the cost, and look for a job folder left under `/tmp` (`ls -d /tmp/job-*`) and a lock left under `runs/locks/`.
 
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/run.py b/.dev/eval-workspaces/exp-autonomy-suite/run.py
index 6f39154cdb..9c129fd52c 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/run.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/run.py
@@ -77,6 +77,37 @@ def _alive(pid, *, group=False):
     return True
 
 
+class CapReached(Refused):
+    """A live job that does not fit under the money cap (exit code 4)."""
+
+
+def counted(runs_dir):
+    """USD the live runs of this freeze count; a step with no cost counts its limit, a run still going the job's."""
+    total = 0
+    for started in Path(runs_dir).glob("*/started.json"):
+        launch = json.loads(started.read_text())  # an unreadable one stops the launch: the money is unknown
+        if launch.get("manifest_sha256", "") != freeze.manifest_hash() or not launch.get("live"):
+            continue  # part 1's folders have neither field
+        try:
+            steps = json.loads(started.with_name("run.json").read_text())["steps"]
+            total += sum(LIMITS[s["name"].split("-")[1]][1] if s["usd"] is None else s["usd"] for s in steps)
+        except (OSError, ValueError, KeyError):
+            total += JOB_LIMITS[1]
+    return total
+
+
+def reserve(run_dir, started, cap_usd):
+    """Write `started.json`; a live job only when its limit fits under the cap, one check at a time."""
+    guard = os.open(run_dir.parent, os.O_RDONLY)
+    try:
+        fcntl.flock(guard, fcntl.LOCK_EX)
+        if started["live"] and not counted(run_dir.parent) + JOB_LIMITS[1] <= (cap_usd or 0):
+            raise CapReached(f"{counted(run_dir.parent):.2f} USD counted; one more job does not fit under {cap_usd}")
+        write_json_atomic(run_dir / "started.json", started)
+    finally:
+        os.close(guard)
+
+
 class Lock:
     """The lock of one cell (job, arm, repeat): a file made exclusively that holds the runner's process id
     and, while a session runs, that session's process group.
@@ -460,7 +491,7 @@ def _version(argv, env=None):
 
 def run_job(
     job, fault, arm, repeat, live, *, workflow_commit, scenario="clean", runs_dir=RUNS, build_options=None,
-    uv_cache=None, seed=False, attempt=1, parallel=1, slot=PROXY_SLOT, alone=False,
+    uv_cache=None, seed=False, attempt=1, parallel=1, slot=PROXY_SLOT, alone=False, cap_usd=None,
 ):  # fmt: skip
     """Run one job in a new job folder and return its run folder `runs/<run_id>/`.
 
@@ -500,7 +531,7 @@ def run_job(
                 "manifest_sha256": freeze.manifest_hash(), "fault": str(fault) if fault else None,
                 "live": live, "attempt": attempt, "parallel": parallel, "seeded": bool(seed),  # seeded never counts
             }
-            write_json_atomic(run_dir / "started.json", {"run_id": run_dir.name, "started": stamp, "runner": os.getpid(), **launch})
+            reserve(run_dir, {"run_id": run_dir.name, "started": stamp, "runner": os.getpid(), **launch}, cap_usd)
             steps, facts = run_steps(box, lock, live=live, scenario=scenario, seed=seed)
         if proxy_log and Path(proxy_log).is_file():
             shutil.copy(proxy_log, box.root / "proxy.log")  # `collect` redacts it with the rest
@@ -612,12 +643,14 @@ def main(argv=None):
     job.add_argument("--uv-cache", type=Path, help="a package cache to copy into the job folder")
     job.add_argument("--seed-defect", action="store_true", help="add two criteria that contradict each other to the plan")
     job.add_argument("--live", action="store_true", help="use the real claude and a model; without it, a fake")
+    job.add_argument("--cap-usd", type=float, help="with --live: the total money the live runs may count")
     job.add_argument("--slot", type=int, choices=(1, 2), default=PROXY_SLOT, help="the proxy slot")
     job.add_argument("--attempt", type=int, default=1)
     job.add_argument("--parallel", type=int, default=1, help="how many jobs run at once, for the record")
     sets = actions.add_parser("schedule", help="run the cells of one set")
     sets.add_argument("--set", required=True, choices=("proof", "calibration", "scored-1", "scored-2"))
     sets.add_argument("--live", action="store_true", help="real model; a scored set needs it")
+    sets.add_argument("--cap-usd", type=float, help="with --live: passed to every job")
     sets.add_argument("--parallel", type=int, choices=(1, 2), default=2)
     sets.add_argument("--workflow-commit", help="a commit or a name of one, resolved once; default: origin/integration")
     good = actions.add_parser("known-good", help="the known right answers of the six jobs, judged; no model")
@@ -631,6 +664,8 @@ def main(argv=None):
     arm_a.add_argument("--workflow-commit", help="a commit or a name of one; default: origin/integration")
     args = parser.parse_args(argv)
     try:
+        if getattr(args, "live", False) and not 0 < (args.cap_usd or 0) < float("inf"):  # before any work
+            raise Refused("a live start needs --cap-usd, a number above 0: the money this go may spend")
         frozen = freeze.manifest()
         if frozen:
             freeze.verify()  # also for a job started by hand: changed files never make a counting run
@@ -645,7 +680,7 @@ def main(argv=None):
                 raise Refused(f"the suite is frozen at {commit}; {args.workflow_commit} is another commit")
             commit = named
         if args.action == "schedule":
-            return schedule.run(args.set, args.live, args.parallel, RUNS, Lock, commit=commit)
+            return schedule.run(args.set, args.live, args.parallel, RUNS, Lock, commit=commit, cap=args.cap_usd)
         if args.action == "baseline":
             return run_baseline(commit, args) or 0
         if args.action == "known-good":
@@ -655,11 +690,11 @@ def main(argv=None):
         run_dir = run_job(
             args.job, patch, args.arm, args.repeat, args.live,
             workflow_commit=commit, runs_dir=RUNS, uv_cache=args.uv_cache, seed=args.seed_defect,
-            slot=args.slot, attempt=args.attempt, parallel=args.parallel,
+            slot=args.slot, attempt=args.attempt, parallel=args.parallel, cap_usd=args.cap_usd,
         )  # fmt: skip
     except (Refused, freeze.Refused, subprocess.CalledProcessError) as refused:  # a `git` call that fails comes before any session
         print(f"refused: {refused}", file=sys.stderr)
-        return 2
+        return 4 if isinstance(refused, CapReached) else 2
     print(run_dir)
     return 0
 
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/schedule.py b/.dev/eval-workspaces/exp-autonomy-suite/schedule.py
index f80e0ef62c..58a4899211 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/schedule.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/schedule.py
@@ -1,4 +1,4 @@
-"""`run.py schedule` (issue 1667, part 06): exit 0 finished, 3 after three broken attempts in a row, 2 refused."""
+"""`run.py schedule` (issue 1667): exit 0 finished, 3 after a broken attempt, 4 at the money cap, 2 refused."""
 
 import json
 import signal
@@ -12,7 +12,6 @@ import freeze
 import score
 
 SUITE = Path(__file__).resolve().parent
-RETRY_DELAYS = (60, 300)  # after the first and the second broken attempt in a row
 MOST_BROKEN = 6
 SCORED = ("scored-1", "scored-2")
 SIGNALS = (signal.SIGINT, signal.SIGTERM, signal.SIGHUP)
@@ -76,16 +75,16 @@ def _judge(run_dir, fault_json, results):
     subprocess.run(argv, check=True, stdout=subprocess.DEVNULL)
 
 
-def _command(cell, live, slot, attempt, parallel, commit):
+def _command(cell, live, slot, attempt, parallel, commit, cap):
     arm, job, fault, repeat = cell
     argv = [sys.executable, str(SUITE / "run.py"), "job", "--job", job, "--arm", arm, "--repeat", str(repeat)]
     argv += ["--slot", str(slot), "--attempt", str(attempt), "--parallel", str(parallel)]
     argv += ["--patch", str(SUITE / "faults" / fault / "fault.patch")] if fault else []
     argv += ["--workflow-commit", commit] if commit else []  # one version for the whole set
-    return argv + (["--live"] if live else [])
+    return argv + (["--live", "--cap-usd", f"{cap:g}"] if live else [])
 
 
-def run(name, live, parallel, runs, lock, *, commit=None, launch=None, judge=_judge, sleep=time.sleep, clock=time.monotonic):
+def run(name, live, parallel, runs, lock, *, commit=None, cap=None, launch=None, judge=_judge, sleep=time.sleep):
     """Run one set. `lock` is the runner's lock class; `launch` and `judge` are replaced in tests."""
     launch = launch or (lambda argv, stdout: subprocess.Popen(argv, stdout=stdout))
     scored, frozen = name in SCORED, freeze.manifest_hash() is not None
@@ -95,7 +94,7 @@ def run(name, live, parallel, runs, lock, *, commit=None, launch=None, judge=_ju
         raise freeze.Refused("already-frozen", f"a live {name} set would fill cells of the scored runs")
     results = runs / "results.jsonl"
     own = lock(runs / "locks" / "schedule.lock")
-    running, ready, in_a_row, code = {}, {}, {}, 0  # running: slot -> (cell, process, its output)
+    running, code = {}, 0  # running: slot -> (cell, process, its output)
 
     def judge_folder(cell, folder):
         if scored:
@@ -109,11 +108,13 @@ def run(name, live, parallel, runs, lock, *, commit=None, launch=None, judge=_ju
                 slot = next((n for n in range(1, parallel + 1) if n not in running), None)
                 if code or not slot:
                     break
-                if ready.get(cell, 0) > clock():
-                    continue
+                before = attempts(results, cell, live)[1]
                 for folder in unjudged(runs, cell, live, lock.held):
                     judge_folder(cell, folder)
                 finished, broken = attempts(results, cell, live)
+                if broken > before:  # no retry: a broken attempt waits for a new go
+                    code = 3
+                    break
                 waiting.remove(cell)
                 if finished:
                     continue
@@ -122,7 +123,7 @@ def run(name, live, parallel, runs, lock, *, commit=None, launch=None, judge=_ju
                 output, got = tempfile.TemporaryFile(), []
                 # a signal between the start and the note of a job would leave it running, so it waits
                 old = [(n, signal.signal(n, lambda number, _: got.append(number))) for n in SIGNALS]
-                running[slot] = (cell, launch(_command(cell, live, slot, broken + 1, parallel, commit), output), output)
+                running[slot] = (cell, launch(_command(cell, live, slot, broken + 1, parallel, commit, cap), output), output)
                 for number, handler in old:
                     signal.signal(number, handler)
                 if got:
@@ -137,6 +138,9 @@ def run(name, live, parallel, runs, lock, *, commit=None, launch=None, judge=_ju
                 cell, _, output = running.pop(slot)
                 output.seek(0)
                 folder = Path((output.read().decode(errors="replace").strip().split("\n"))[-1])
+                if status == 4:  # the job's own cap check: nothing more starts
+                    code = 4
+                    continue
                 found = [folder] if (folder / "started.json").is_file() else unjudged(runs, cell, live, lock.held)
                 if status == 2 or not found:  # a job that crashed may have left a folder and printed nothing
                     print(f"schedule: the job of {cell} ended with {status} and no run", file=sys.stderr)
@@ -145,15 +149,8 @@ def run(name, live, parallel, runs, lock, *, commit=None, launch=None, judge=_ju
                 before = attempts(results, cell, live)[1]
                 for folder in found:
                     judge_folder(cell, folder)
-                finished, broken = attempts(results, cell, live)
-                if broken == before:  # a run, not a broken attempt
-                    continue
-                in_a_row[cell] = in_a_row.get(cell, 0) + 1
-                if in_a_row[cell] > len(RETRY_DELAYS):  # also when this attempt was the sixth in all
+                if attempts(results, cell, live)[1] > before:  # no retry: the running job ends, nothing more starts
                     code = code or 3
-                elif not finished:
-                    ready[cell] = clock() + RETRY_DELAYS[in_a_row[cell] - 1]
-                    waiting.insert(0, cell)
     finally:
         for _, process, _ in running.values():  # `run.py` turns this into its own clean-up
             process.terminate()
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py
index 16da91e748..962122f103 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py
@@ -1,10 +1,12 @@
 """The limits of a job, the lock of its cell, the run record and the command line."""
 
+import fcntl
 import json
 import os
 import shutil
 import signal
 import subprocess
+import threading
 import time
 
 import pytest
@@ -201,7 +203,7 @@ def test_a_live_runner_that_is_told_to_stop_also_stops_its_proxy(tmp_path, monke
     try:
         with pytest.raises(SystemExit):
             run.run_job(
-                "J1", None, "B", 1, True, workflow_commit="HEAD", runs_dir=tmp_path / "runs", build_options=build_options
+                "J1", None, "B", 1, True, cap_usd=150, workflow_commit="HEAD", runs_dir=tmp_path / "runs", build_options=build_options
             )
     finally:
         signal.signal(signal.SIGTERM, before)
@@ -219,7 +221,7 @@ def test_a_credential_in_a_path_a_session_chose_is_not_written_into_the_run_reco
     monkeypatch.setattr(run.proxy, "stop", lambda slot: None)
     monkeypatch.setattr(run, "run_steps", lambda box, lock, **more: ([step], facts))
     run_dir = run.run_job(
-        "J1", None, "B", 1, True, workflow_commit="HEAD", runs_dir=tmp_path / "runs", build_options=build_options
+        "J1", None, "B", 1, True, cap_usd=150, workflow_commit="HEAD", runs_dir=tmp_path / "runs", build_options=build_options
     )
     text = (run_dir / "run.json").read_text()
     assert TOKEN not in text and "/sc:implement plans/" in text and json.loads(text)["usd"] == 1.0
@@ -426,7 +428,7 @@ def test_a_live_run_goes_through_one_proxy_that_stops_after_the_sessions(tmp_pat
     monkeypatch.setattr(run.proxy, "stop", lambda slot: calls.append(("stop", slot)))
     monkeypatch.setattr(run, "run_steps", steps)
     run_dir = run.run_job(
-        "J1", None, "B", 1, True, workflow_commit="HEAD", runs_dir=tmp_path / "runs", build_options=build_options
+        "J1", None, "B", 1, True, cap_usd=150, workflow_commit="HEAD", runs_dir=tmp_path / "runs", build_options=build_options
     )
     assert calls == [
         ("start", 1, {"upstream": "https://gateway.invalid"}),
@@ -441,7 +443,7 @@ def test_a_live_run_goes_through_one_proxy_that_stops_after_the_sessions(tmp_pat
 def test_a_live_run_without_a_gateway_address_exits_2(tmp_path, monkeypatch):
     world, build_options = options(tmp_path)
     with pytest.raises(run.Refused, match="gateway address"):
-        run.run_job("J1", None, "B", 1, True, workflow_commit="HEAD", runs_dir=tmp_path / "runs", build_options=build_options)
+        run.run_job("J1", None, "B", 1, True, cap_usd=150, workflow_commit="HEAD", runs_dir=tmp_path / "runs", build_options=build_options)
     assert not list((tmp_path / "runs/locks").iterdir())
 
 
@@ -469,3 +471,67 @@ def test_a_name_that_is_no_job_or_no_plain_word_is_refused(tmp_path, monkeypatch
     with pytest.raises(SystemExit) as refused:
         run.main(["job", *args, "--workflow-commit", "HEAD"])
     assert refused.value.code == 2 and not (tmp_path / "runs").exists()
+
+
+def _made_run(runs, name, steps=None, **launch):
+    folder = runs / name
+    folder.mkdir(parents=True)
+    fields = {"manifest_sha256": None, "live": True, **launch}
+    (folder / "started.json").write_text(json.dumps({"run_id": name, **fields}))
+    if steps is not None:
+        (folder / "run.json").write_text(json.dumps({"steps": [{"name": n, "usd": usd} for n, usd in steps]}))
+
+
+def test_the_money_counted_is_that_of_this_freeze_s_live_runs(tmp_path):
+    _made_run(tmp_path, "a", [("1-plan", 1.5), ("2-review-1", None), ("3-build", 2.0)])  # 1.5 + 5 + 2
+    _made_run(tmp_path, "crashed")  # no run.json: the job's limit
+    _made_run(tmp_path, "stand-in", [("1-plan", 9.0)], live=False)
+    _made_run(tmp_path, "other-freeze", [("1-plan", 9.0)], manifest_sha256="x")
+    (tmp_path / "part-1").mkdir()
+    (tmp_path / "part-1/started.json").write_text('{"run_id": "part-1"}')  # no launch fields
+    assert run.counted(tmp_path) == 8.5 + 30
+
+
+@pytest.mark.parametrize("cap, fits", [(68.5, True), (68.4, False), (None, False), (float("nan"), False)])
+def test_a_live_job_starts_only_when_its_limit_fits_under_the_cap(tmp_path, monkeypatch, cap, fits):
+    world, build_options = options(tmp_path)
+    world.environ.update(ANTHROPIC_AUTH_TOKEN=TOKEN, GW_PROXY_UPSTREAM="https://gateway.invalid")
+    _made_run(tmp_path / "runs", "a", [("1-plan", 8.5)])
+    _made_run(tmp_path / "runs", "crashed")
+    monkeypatch.setattr(run.proxy, "start", lambda slot, **more: ("http://127.0.0.1:31101", None))
+    monkeypatch.setattr(run.proxy, "stop", lambda slot: None)
+    ran = []
+    monkeypatch.setattr(run, "run_steps", lambda box, lock, **more: ran.append(1) or ([], {}))
+
+    def start():
+        return run.run_job(
+            "J1", None, "B", 1, True, cap_usd=cap, workflow_commit="HEAD", runs_dir=tmp_path / "runs",
+            build_options=build_options,
+        )  # fmt: skip
+
+    if fits:
+        assert start().is_dir() and ran
+    else:
+        with pytest.raises(run.Refused):
+            start()
+        assert not ran and not list((tmp_path / "runs").glob("J1-*"))
+
+
+def test_a_job_that_waits_for_the_check_sees_the_one_that_passed_it(tmp_path):
+    runs, seen = tmp_path, []
+    held = os.open(runs, os.O_RDONLY)
+    fcntl.flock(held, fcntl.LOCK_EX)
+    waiting = threading.Thread(target=lambda: seen.append(_reserve(runs)))
+    waiting.start()
+    _made_run(runs, "first")  # the job that holds the check writes its folder, then lets go
+    os.close(held)
+    waiting.join(timeout=10)
+    assert seen == ["refused"]
+
+
+def _reserve(runs):
+    try:
+        run.reserve(runs / "second", {"live": True, "manifest_sha256": None}, 45)
+    except run.CapReached:
+        return "refused"
+    return "passed"
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_proof_note.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_proof_note.py
index c045b72deb..c39904497f 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_proof_note.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_proof_note.py
@@ -6,7 +6,8 @@ import pytest
 import run
 
 PROOF_RUN = "uv run python .dev/eval-workspaces/exp-autonomy-suite/run.py job --job J1 --live"
-REPAIR_RUN = PROOF_RUN + " --seed-defect"
+REPAIR_RUN = PROOF_RUN + " --seed-defect --cap-usd 60"
+PROOF_RUN += " --cap-usd 30"
 
 
 def test_the_note_holds_the_command_lines_the_sections_and_the_table_row():
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py
index fda4585a81..03e67bf50b 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py
@@ -79,7 +79,7 @@ class Made:
         self.runs.mkdir(exist_ok=True)
         return schedule.run(
             name, live, parallel, self.runs, run.Lock, launch=self.launch, judge=self.judge,
-            sleep=self.sleep, clock=lambda: self.clock,
+            sleep=self.sleep, cap=150 if live else None,
         )  # fmt: skip
 
 
@@ -141,16 +141,18 @@ def test_changed_files_stop_a_scored_set_before_the_next_cell(tmp_path, frozen,
     assert len(made.launched) == 1 and made.ended == ["terminate", "wait"]
 
 
-def test_a_broken_cell_is_retried_after_60_and_300_seconds_and_then_stops(tmp_path):
-    made = Made(tmp_path, ["BROKEN"] * 3)
-    assert made.run("proof", live=False) == 3
-    assert [(entry[1], entry[4]) for entry in made.launched] == [("J1", 1), ("J1", 2), ("J1", 3)]
-    assert sum(made.waits) >= 360
+def test_the_first_broken_record_stops_the_set_with_no_retry(tmp_path):
+    made = Made(tmp_path, ["BROKEN"])
+    assert made.run("calibration", live=False, parallel=1) == 3
+    assert len(made.launched) == 1
+    assert made.run("calibration", live=False, parallel=1) == 0  # a new start is a new go
+    assert made.launched[1][4] == 2 and len(made.launched) == 10
 
 
-def test_two_broken_attempts_then_a_run(tmp_path):
-    made = Made(tmp_path, ["BROKEN", "BROKEN", "PASS"])
-    assert made.run("proof", live=False) == 0 and [entry[4] for entry in made.launched] == [1, 2, 3]
+def test_a_broken_record_found_before_a_launch_stops_the_set_too(tmp_path):
+    made = Made(tmp_path, ["BROKEN"])
+    made.folder(made.runs / "J1-C1-1-old", live=False, fault=None, seeded=False)
+    assert made.run("proof", live=False) == 3 and not made.launched
 
 
 def test_a_stand_in_record_does_not_finish_a_live_cell(tmp_path):
@@ -272,18 +274,11 @@ def test_a_half_written_lock_counts_as_held(tmp_path):
     assert "J1-C1-1-old" not in made.judged
 
 
-def test_three_broken_in_a_row_stop_also_when_they_reach_six(tmp_path):
-    made = Made(tmp_path, ["BROKEN"] * 6)
-    assert made.run("proof", live=False) == 3
-    made.outcomes = ["BROKEN"] * 3
-    assert made.run("proof", live=False) == 3
-
-
-def test_a_crashed_job_that_left_a_folder_is_judged_and_retried(tmp_path):
-    made = Made(tmp_path, ["BROKEN", "PASS"])
+def test_a_crashed_job_that_left_a_folder_is_judged(tmp_path):
+    made = Made(tmp_path, ["BROKEN"])
     made.code, made.printed = 1, False
-    assert made.run("proof", live=False) == 0
-    assert len(made.judged) == 2 and [entry[4] for entry in made.launched] == [1, 2]
+    assert made.run("proof", live=False) == 3
+    assert len(made.judged) == 1 and len(made.launched) == 1
 
 
 def test_changed_files_stop_a_scored_set_before_a_run_is_judged(tmp_path, frozen, monkeypatch):
@@ -380,3 +375,30 @@ def test_a_set_of_a_frozen_suite_refuses_another_commit(tmp_path, monkeypatch, c
     monkeypatch.setattr(schedule, "run", lambda *args, **more: pytest.fail("no set may start"))
     assert run.main(["schedule", "--set", "calibration", "--workflow-commit", "HEAD"]) == 2
     assert "another commit" in capsys.readouterr().err
+
+
+def test_a_job_that_does_not_fit_under_the_cap_stops_the_set(tmp_path):
+    made = Made(tmp_path)
+    made.code, made.folders = 4, False
+    assert made.run("calibration", parallel=1) == 4 and len(made.launched) == 1
+
+
+def test_a_live_set_passes_its_cap_to_every_job(tmp_path):
+    made, seen = Made(tmp_path), []
+
+    def launch(argv, stdout, real=made.launch):
+        seen.append(argv[argv.index("--cap-usd") + 1])
+        return real(argv, stdout)
+
+    made.launch = launch
+    assert made.run("calibration") == 0 and set(seen) == {"150"} and len(seen) == 9
+
+
+@pytest.mark.parametrize("cap", [[], ["--cap-usd", "0"], ["--cap-usd", "nan"], ["--cap-usd", "inf"]])
+@pytest.mark.parametrize("command", [["schedule", "--set", "proof"], ["job", "--job", "J1"]])
+def test_a_live_start_with_no_real_cap_is_refused(tmp_path, monkeypatch, capsys, command, cap):
+    monkeypatch.setattr(run, "RUNS", tmp_path / "runs")
+    monkeypatch.setattr(run, "run_job", lambda *args, **more: pytest.fail("no job may start"))
+    monkeypatch.setattr(schedule, "run", lambda *args, **more: pytest.fail("no set may start"))
+    assert run.main([*command, "--live", "--workflow-commit", "HEAD", *cap]) == 2
+    assert "--cap-usd" in capsys.readouterr().err
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t3-red.md b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t3-red.md
new file mode 100644
index 0000000000..d60a0f96b3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t3-red.md
@@ -0,0 +1,434 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py -q -p no:cacheprovider
+exit code: 1
+result: fail
+complete: yes
+summary: kind=pytest kept=426 of=458 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t3-red-20261227T203616Z-f3d49f1d.log sha256=f3d49f1d29e63f4a84f84bb3af5ee499164a8f8a970cbb6817e255db2a79a63f bytes=34265 lines=458 redactions=0
+@@ raw 3-378 sha256=1e89b6a79c37bc026b15130e7dc18e93d9952d00f4619e9c725589c84da1dcbc
+=================================== FAILURES ===================================
+__________ test_an_unscored_set_runs_its_cells_in_order[proof-cells0] __________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:103: in test_an_unscored_set_runs_its_cells_in_order
+    assert made.run(name, live=False) == 0
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+_______ test_an_unscored_set_runs_its_cells_in_order[calibration-cells1] _______
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:103: in test_an_unscored_set_runs_its_cells_in_order
+    assert made.run(name, live=False) == 0
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+_____ test_a_scored_set_runs_two_at_a_time_and_a_second_start_runs_nothing _____
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:109: in test_a_scored_set_runs_two_at_a_time_and_a_second_start_runs_nothing
+    assert made.run("scored-1") == 0
+           ^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+___ test_a_set_that_may_not_run_is_refused_with_no_job[scored-1-False-True] ____
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:127: in test_a_set_that_may_not_run_is_refused_with_no_job
+    made.run(name, live=live)
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+___ test_a_set_that_may_not_run_is_refused_with_no_job[scored-1-True-False] ____
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:127: in test_a_set_that_may_not_run_is_refused_with_no_job
+    made.run(name, live=live)
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+_____ test_a_set_that_may_not_run_is_refused_with_no_job[proof-True-True] ______
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:127: in test_a_set_that_may_not_run_is_refused_with_no_job
+    made.run(name, live=live)
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+__ test_a_set_that_may_not_run_is_refused_with_no_job[calibration-True-True] ___
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:127: in test_a_set_that_may_not_run_is_refused_with_no_job
+    made.run(name, live=live)
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+__________ test_changed_files_stop_a_scored_set_before_the_next_cell ___________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:140: in test_changed_files_stop_a_scored_set_before_the_next_cell
+    made.run("scored-1")
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+___________ test_the_first_broken_record_stops_the_set_with_no_retry ___________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:146: in test_the_first_broken_record_stops_the_set_with_no_retry
+    assert made.run("calibration", live=False, parallel=1) == 3
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+_________ test_a_broken_record_found_before_a_launch_stops_the_set_too _________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:155: in test_a_broken_record_found_before_a_launch_stops_the_set_too
+    assert made.run("proof", live=False) == 3 and not made.launched
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+______________ test_a_stand_in_record_does_not_finish_a_live_cell ______________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:160: in test_a_stand_in_record_does_not_finish_a_live_cell
+    assert made.run("proof", live=False) == 0
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+____________ test_an_ended_unjudged_run_is_judged_and_not_run_again ____________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:167: in test_an_ended_unjudged_run_is_judged_and_not_run_again
+    assert made.run("proof", live=False) == 0
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+__ test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell[launch0] ___
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:177: in test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell
+    assert made.run("proof", live=False) == 0
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+__ test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell[launch1] ___
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:177: in test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell
+    assert made.run("proof", live=False) == 0
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+__ test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell[launch2] ___
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:177: in test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell
+    assert made.run("proof", live=False) == 0
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+__ test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell[launch3] ___
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:177: in test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell
+    assert made.run("proof", live=False) == 0
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+________ test_a_refused_job_or_one_with_no_folder_stops_the_schedule[2] ________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:185: in test_a_refused_job_or_one_with_no_folder_stops_the_schedule
+    assert made.run("calibration", live=False, parallel=1) == 2 and len(made.launched) == 1
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+________ test_a_refused_job_or_one_with_no_folder_stops_the_schedule[1] ________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:185: in test_a_refused_job_or_one_with_no_folder_stops_the_schedule
+    assert made.run("calibration", live=False, parallel=1) == 2 and len(made.launched) == 1
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+__________________ test_an_interrupted_schedule_ends_its_jobs __________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:201: in test_an_interrupted_schedule_ends_its_jobs
+    made.run("calibration", live=False)
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+______________________ test_a_second_schedule_is_refused _______________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:210: in test_a_second_schedule_is_refused
+    made.run("proof", live=False)
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+_ test_a_run_whose_runner_and_session_are_gone_is_judged_and_not_paid_again[lock0] _
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:264: in test_a_run_whose_runner_and_session_are_gone_is_judged_and_not_paid_again
+    assert made.run("proof", live=False) == 0
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+_ test_a_run_whose_runner_and_session_are_gone_is_judged_and_not_paid_again[lock1] _
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:264: in test_a_run_whose_runner_and_session_are_gone_is_judged_and_not_paid_again
+    assert made.run("proof", live=False) == 0
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+___________________ test_a_half_written_lock_counts_as_held ____________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:273: in test_a_half_written_lock_counts_as_held
+    made.run("proof", live=False)
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+_______________ test_a_crashed_job_that_left_a_folder_is_judged ________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:280: in test_a_crashed_job_that_left_a_folder_is_judged
+    assert made.run("proof", live=False) == 3
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+_________ test_changed_files_stop_a_scored_set_before_a_run_is_judged __________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:294: in test_changed_files_stop_a_scored_set_before_a_run_is_judged
+    made.run("scored-1")
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+_______________ test_copies_of_one_broken_record_are_one_attempt _______________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:314: in test_copies_of_one_broken_record_are_one_attempt
+    assert made.run("proof", live=False) == 0
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+___________ test_a_signal_while_a_job_is_started_still_ends_that_job ___________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:332: in test_a_signal_while_a_job_is_started_still_ends_that_job
+    made.run("proof", live=False)
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+_ test_records_of_one_run_that_differ_stop_the_schedule_as_they_stop_the_scorer _
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:346: in test_records_of_one_run_that_differ_stop_the_schedule_as_they_stop_the_scorer
+    made.run("proof", live=False)
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+___________ test_a_job_that_does_not_fit_under_the_cap_stops_the_set ___________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:383: in test_a_job_that_does_not_fit_under_the_cap_stops_the_set
+    assert made.run("calibration", parallel=1) == 4 and len(made.launched) == 1
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+_________________ test_a_live_set_passes_its_cap_to_every_job __________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:394: in test_a_live_set_passes_its_cap_to_every_job
+    assert made.run("calibration") == 0 and set(seen) == {"150"} and len(seen) == 9
+           ^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:80: in run
+    return schedule.run(
+E   TypeError: run() got an unexpected keyword argument 'cap'
+_________ test_a_live_start_with_no_real_cap_is_refused[command0-cap0] _________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:403: in test_a_live_start_with_no_real_cap_is_refused
+    assert run.main([*command, "--live", "--workflow-commit", "HEAD", *cap]) == 2
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/run.py:648: in main
+    return schedule.run(args.set, args.live, args.parallel, RUNS, Lock, commit=commit)
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:402: in <lambda>
+    monkeypatch.setattr(schedule, "run", lambda *args, **more: pytest.fail("no set may start"))
+                                                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+E   Failed: no set may start
+_________ test_a_live_start_with_no_real_cap_is_refused[command0-cap1] _________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:403: in test_a_live_start_with_no_real_cap_is_refused
+    assert run.main([*command, "--live", "--workflow-commit", "HEAD", *cap]) == 2
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/run.py:632: in main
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
+run.py: error: unrecognized arguments: --cap-usd 0
+_________ test_a_live_start_with_no_real_cap_is_refused[command0-cap2] _________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:403: in test_a_live_start_with_no_real_cap_is_refused
+    assert run.main([*command, "--live", "--workflow-commit", "HEAD", *cap]) == 2
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/run.py:632: in main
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
+run.py: error: unrecognized arguments: --cap-usd nan
+_________ test_a_live_start_with_no_real_cap_is_refused[command0-cap3] _________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:403: in test_a_live_start_with_no_real_cap_is_refused
+    assert run.main([*command, "--live", "--workflow-commit", "HEAD", *cap]) == 2
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/run.py:632: in main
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
+run.py: error: unrecognized arguments: --cap-usd inf
+_________ test_a_live_start_with_no_real_cap_is_refused[command1-cap0] _________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:403: in test_a_live_start_with_no_real_cap_is_refused
+    assert run.main([*command, "--live", "--workflow-commit", "HEAD", *cap]) == 2
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/run.py:655: in main
+    run_dir = run_job(
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:401: in <lambda>
+    monkeypatch.setattr(run, "run_job", lambda *args, **more: pytest.fail("no job may start"))
+                                                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+E   Failed: no job may start
+_________ test_a_live_start_with_no_real_cap_is_refused[command1-cap1] _________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:403: in test_a_live_start_with_no_real_cap_is_refused
+    assert run.main([*command, "--live", "--workflow-commit", "HEAD", *cap]) == 2
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/run.py:632: in main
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
+run.py: error: unrecognized arguments: --cap-usd 0
+_________ test_a_live_start_with_no_real_cap_is_refused[command1-cap2] _________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:403: in test_a_live_start_with_no_real_cap_is_refused
+    assert run.main([*command, "--live", "--workflow-commit", "HEAD", *cap]) == 2
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/run.py:632: in main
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
+run.py: error: unrecognized arguments: --cap-usd nan
+_________ test_a_live_start_with_no_real_cap_is_refused[command1-cap3] _________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py:403: in test_a_live_start_with_no_real_cap_is_refused
+    assert run.main([*command, "--live", "--workflow-commit", "HEAD", *cap]) == 2
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/run.py:632: in main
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
+run.py: error: unrecognized arguments: --cap-usd inf
+_________ test_a_live_runner_that_is_told_to_stop_also_stops_its_proxy _________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:205: in test_a_live_runner_that_is_told_to_stop_also_stops_its_proxy
+    run.run_job(
+E   TypeError: run_job() got an unexpected keyword argument 'cap_usd'
+_ test_a_credential_in_a_path_a_session_chose_is_not_written_into_the_run_record _
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:223: in test_a_credential_in_a_path_a_session_chose_is_not_written_into_the_run_record
+    run_dir = run.run_job(
+E   TypeError: run_job() got an unexpected keyword argument 'cap_usd'
+_____ test_a_live_run_goes_through_one_proxy_that_stops_after_the_sessions _____
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:430: in test_a_live_run_goes_through_one_proxy_that_stops_after_the_sessions
+    run_dir = run.run_job(
+E   TypeError: run_job() got an unexpected keyword argument 'cap_usd'
+______________ test_a_live_run_without_a_gateway_address_exits_2 _______________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:446: in test_a_live_run_without_a_gateway_address_exits_2
+    run.run_job("J1", None, "B", 1, True, cap_usd=150, workflow_commit="HEAD", runs_dir=tmp_path / "runs", build_options=build_options)
+E   TypeError: run_job() got an unexpected keyword argument 'cap_usd'
+__________ test_the_money_counted_is_that_of_this_freeze_s_live_runs ___________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:492: in test_the_money_counted_is_that_of_this_freeze_s_live_runs
+    assert run.counted(tmp_path) == 8.5 + 30
+           ^^^^^^^^^^^
+E   AttributeError: module 'run' has no attribute 'counted'
+___ test_a_live_job_starts_only_when_its_limit_fits_under_the_cap[68.5-True] ___
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:512: in test_a_live_job_starts_only_when_its_limit_fits_under_the_cap
+    assert start().is_dir() and ran
+           ^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:506: in start
+    return run.run_job(
+E   TypeError: run_job() got an unexpected keyword argument 'cap_usd'
+__ test_a_live_job_starts_only_when_its_limit_fits_under_the_cap[68.4-False] ___
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:515: in test_a_live_job_starts_only_when_its_limit_fits_under_the_cap
+    start()
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:506: in start
+    return run.run_job(
+E   TypeError: run_job() got an unexpected keyword argument 'cap_usd'
+__ test_a_live_job_starts_only_when_its_limit_fits_under_the_cap[None-False] ___
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:515: in test_a_live_job_starts_only_when_its_limit_fits_under_the_cap
+    start()
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:506: in start
+    return run.run_job(
+E   TypeError: run_job() got an unexpected keyword argument 'cap_usd'
+___ test_a_live_job_starts_only_when_its_limit_fits_under_the_cap[nan-False] ___
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:515: in test_a_live_job_starts_only_when_its_limit_fits_under_the_cap
+    start()
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:506: in start
+    return run.run_job(
+E   TypeError: run_job() got an unexpected keyword argument 'cap_usd'
+_______ test_a_job_that_waits_for_the_check_sees_the_one_that_passed_it ________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:528: in test_a_job_that_waits_for_the_check_sees_the_one_that_passed_it
+    assert seen == ["refused"]
+E   AssertionError: assert [] == ['refused']
+E     
+E     Right contains one more item: 'refused'
+E     Use -v to get more diff
+@@ raw 409-458 sha256=6c6e97da0aece89cc31ab95b9607c61396ea865c79f370d1c788e27f3764883b
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_an_unscored_set_runs_its_cells_in_order[proof-cells0]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_an_unscored_set_runs_its_cells_in_order[calibration-cells1]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_scored_set_runs_two_at_a_time_and_a_second_start_runs_nothing
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_set_that_may_not_run_is_refused_with_no_job[scored-1-False-True]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_set_that_may_not_run_is_refused_with_no_job[scored-1-True-False]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_set_that_may_not_run_is_refused_with_no_job[proof-True-True]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_set_that_may_not_run_is_refused_with_no_job[calibration-True-True]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_changed_files_stop_a_scored_set_before_the_next_cell
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_the_first_broken_record_stops_the_set_with_no_retry
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_broken_record_found_before_a_launch_stops_the_set_too
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_stand_in_record_does_not_finish_a_live_cell
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_an_ended_unjudged_run_is_judged_and_not_run_again
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell[launch0]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell[launch1]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell[launch2]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_an_unjudged_run_of_another_launch_is_not_taken_for_the_cell[launch3]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_refused_job_or_one_with_no_folder_stops_the_schedule[2]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_refused_job_or_one_with_no_folder_stops_the_schedule[1]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_an_interrupted_schedule_ends_its_jobs
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_second_schedule_is_refused
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_run_whose_runner_and_session_are_gone_is_judged_and_not_paid_again[lock0]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_run_whose_runner_and_session_are_gone_is_judged_and_not_paid_again[lock1]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_half_written_lock_counts_as_held
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_crashed_job_that_left_a_folder_is_judged
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_changed_files_stop_a_scored_set_before_a_run_is_judged
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_copies_of_one_broken_record_are_one_attempt
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_signal_while_a_job_is_started_still_ends_that_job
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_records_of_one_run_that_differ_stop_the_schedule_as_they_stop_the_scorer
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_job_that_does_not_fit_under_the_cap_stops_the_set
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_live_set_passes_its_cap_to_every_job
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_live_start_with_no_real_cap_is_refused[command0-cap0]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_live_start_with_no_real_cap_is_refused[command0-cap1]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_live_start_with_no_real_cap_is_refused[command0-cap2]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_live_start_with_no_real_cap_is_refused[command0-cap3]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_live_start_with_no_real_cap_is_refused[command1-cap0]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_live_start_with_no_real_cap_is_refused[command1-cap1]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_live_start_with_no_real_cap_is_refused[command1-cap2]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_schedule.py::test_a_live_start_with_no_real_cap_is_refused[command1-cap3]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_live_runner_that_is_told_to_stop_also_stops_its_proxy
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_credential_in_a_path_a_session_chose_is_not_written_into_the_run_record
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_live_run_goes_through_one_proxy_that_stops_after_the_sessions
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_live_run_without_a_gateway_address_exits_2
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_the_money_counted_is_that_of_this_freeze_s_live_runs
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_live_job_starts_only_when_its_limit_fits_under_the_cap[68.5-True]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_live_job_starts_only_when_its_limit_fits_under_the_cap[68.4-False]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_live_job_starts_only_when_its_limit_fits_under_the_cap[None-False]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_live_job_starts_only_when_its_limit_fits_under_the_cap[nan-False]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_a_job_that_waits_for_the_check_sees_the_one_that_passed_it
+48 failed, 37 passed, 1 warning in 47.76s
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t3-test.md b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t3-test.md
new file mode 100644
index 0000000000..51f7ddb574
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t3-test.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=9 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t3-test-20261227T204227Z-a727eb65.log sha256=a727eb6542ac39567876afc35ae83dbfbe972508092b1d77e4e7b7e602a1e069 bytes=672 lines=9 redactions=0
+@@ raw 9-9 sha256=858181a87a257e7799c521eda24da262e5103277a545419b2bfe3b9c46feb15d
+558 passed in 175.05s (0:02:55)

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
