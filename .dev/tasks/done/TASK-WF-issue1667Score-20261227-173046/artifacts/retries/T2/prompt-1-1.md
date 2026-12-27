58c513483bc9b1253dd51de7cd5fd4135190cc4f
Review one task for spec compliance.

Task brief: ## Task 2: Record the freeze in every run (N2)

Depends on: Task 1

With a manifest, `run.py job`, `baseline` and `known-good` use its `workflow_commit`, and a `--workflow-commit` that resolves to another id is refused. Whenever the manifest file exists, `run.py job`, also when started by hand, runs `freeze.verify` before any work and exits 2 on any difference (C1). `run.py` writes into `started.json` and `run.json` the sha256 of `manifest.json` (null with no manifest), `fault`, `live`, `attempt` and `parallel`; `judge.py` takes these from `started.json` when a crashed run has no `run.json`, so a crash counts as a BROKEN record of its cell, and copies `live` and `parallel` into each record. `baseline` appends to `runs/results.jsonl` one record per fault (`run_id` made of arm `A`, the baseline's time stamp and the fault name (N6), `arm` `A`, `fault`, `noticed`, `tests_noticed`, `lint_noticed`, `clean_test_exit`, `clean_lint_exit` and `clean_timed_out` of the clean clone, `timed_out` of the fault's clone, `freeze`) (C3).

Acceptance criteria:
T2.AC1: A run record and a baseline record carry the manifest hash when a manifest exists, else null; a crashed run's record carries its cell, fault, `live` and hash.
T2.AC2: `conftest.py` has an automatic fixture that points `freeze.MANIFEST` at a temporary folder for every test (N3).
T2.AC3: With a manifest, another `--workflow-commit` is refused before any work.
T2.AC4: With a manifest and a changed frozen file, `run.py job` started by hand exits 2 before any work, and no run folder is made (C1).
T2.AC5: `tests/test_freeze.py`, `tests/test_baseline.py`, `tests/test_limits.py` and every `tests/test_judge_*.py` pass; `./artifacts/t2-test.md` holds the summary.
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

Start sha: 58c513483bc9b1253dd51de7cd5fd4135190cc4f
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/conftest.py b/.dev/eval-workspaces/exp-autonomy-suite/conftest.py
index e5efc8e9db..8996c39ab4 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/conftest.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/conftest.py
@@ -18,3 +18,11 @@ def no_workflow_copy(monkeypatch):
     import sandbox
 
     monkeypatch.setattr(sandbox, "_install_workflow", lambda box, commit, patch: None)
+
+
+@pytest.fixture(autouse=True)
+def no_manifest(tmp_path_factory, monkeypatch):
+    """No test reads the real freeze: the manifest of a test is in a folder of its own."""
+    import freeze
+
+    monkeypatch.setattr(freeze, "MANIFEST", tmp_path_factory.mktemp("freeze") / "manifest.json")
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/judge.py b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
index 9927b1d3f8..9270687f10 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/judge.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/judge.py
@@ -503,11 +503,14 @@ def _rejections(run_dir, views, nulls):
 
 def _from_run_id(run_dir):
     """What `run.json` would say, as far as the run id in `started.json` tells it."""
-    run_id = str((_load(run_dir / "started.json") or {}).get("run_id") or run_dir.name)
+    started = _load(run_dir / "started.json") or {}
+    run_id = str(started.get("run_id") or run_dir.name)
     job, arm, repeat = [*run_id.rsplit("-", 4), "", ""][:3]
     return {"run_id": run_id, "job": job, "arm": arm, "repeat": int(repeat) if repeat.isdigit() else None,
             "attempt": None, "fault": None, "live": False, "manifest_sha256": None, "steps": [],
-            "protected": {"start": {}}, "hidden_check": None, "hidden_check_reason": None}  # fmt: skip
+            "protected": {"start": {}}, "hidden_check": None, "hidden_check_reason": None,
+            **{key: started[key] for key in ("attempt", "fault", "live", "manifest_sha256", "parallel", "seeded")
+               if key in started}}  # fmt: skip
 
 
 def _outcome(reasons):
@@ -607,6 +610,7 @@ def judge(run_dir, fault_json=None):
         "seconds": _sum([s["seconds"] for s in steps]),
         "served": served or None,
         "freeze": run["manifest_sha256"],
+        **{key: run.get(key) for key in ("live", "parallel", "seeded")},  # what the scorer asks about a launch
         "fault_loaded": _fault_loaded(run_dir, fault_json, nulls),
         "grader_model": "claude-haiku-5-5" if "claude-haiku-5-5" in served else None,
         "invalid_grader_replies": _rejections(run_dir, views, nulls),
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/run.py b/.dev/eval-workspaces/exp-autonomy-suite/run.py
index e65867b93c..b0b1b870fe 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/run.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/run.py
@@ -26,6 +26,7 @@ from datetime import datetime, timezone
 from pathlib import Path
 
 import baseline
+import freeze
 import sandbox
 import yaml
 
@@ -448,7 +449,7 @@ def _version(argv, env=None):
 
 def run_job(
     job, fault, arm, repeat, live, *, workflow_commit, scenario="clean", runs_dir=RUNS, build_options=None,
-    uv_cache=None, seed=False,
+    uv_cache=None, seed=False, attempt=1, parallel=1,
 ):  # fmt: skip
     """Run one job in a new job folder and return its run folder `runs/<run_id>/`.
 
@@ -484,7 +485,16 @@ def run_job(
                 # only here: the same kinds of error after the sessions (the clean-up) are not a refusal
                 raise Refused(str(error)) from error
             at_the_end.callback(sandbox.remove, box)
-            write_json_atomic(run_dir / "started.json", {"run_id": run_dir.name, "started": stamp, "runner": os.getpid()})
+            launch = {  # in both files, so that the record of a crashed run keeps them
+                "manifest_sha256": freeze.manifest_hash(),
+                "fault": str(fault) if fault else None,
+                "live": live,
+                "attempt": attempt,
+                "parallel": parallel,
+                "seeded": bool(seed),  # a run with a planted contradiction never fills a scored cell
+            }
+            started = {"run_id": run_dir.name, "started": stamp, "runner": os.getpid(), **launch}
+            write_json_atomic(run_dir / "started.json", started)
             steps, facts = run_steps(box, lock, live=live, scenario=scenario, seed=seed)
         if proxy_log and Path(proxy_log).is_file():
             shutil.copy(proxy_log, box.root / "proxy.log")  # `collect` redacts it with the rest
@@ -492,15 +502,11 @@ def run_job(
         record = {
             "run_id": run_dir.name,
             "job": job,
-            "fault": str(fault) if fault else None,
             "arm": arm,
             "repeat": repeat,
-            "attempt": 1,
             "workflow_commit": workflow_commit,
-            "manifest_sha256": None,
-            "manifest_note": "the freeze of the suite is part 6 of issue 1667",
+            **launch,
             "versions": {"claude": redact(claude, box.secrets), "uv": _version(["uv", "--version"]), "python": platform.python_version()},
-            "live": live,
             "uv_cache": str(uv_cache) if uv_cache else "empty",
             # paths and names a session chose go into the steps and the facts, and no other file of a run
             # is kept unredacted
@@ -510,7 +516,6 @@ def run_job(
             **_clean(facts, box.secrets),
             **hidden_check(box, job),
             "stale_lock_replaced": lock.replaced,
-            "parallel": 1,
         }
         # the record first: it must exist even when the collection fails
         write_json_atomic(run_dir / "run.json", record)
@@ -535,11 +540,23 @@ def run_baseline(commit, args):
             raise Refused(str(error)) from error
         stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
         write_json_atomic(RUNS / f"baseline-{stamp}-{secrets.token_hex(2)}.json", record)
+        _baseline_rows(record, stamp)
         print(json.dumps(record, indent=2))
     finally:
         lock.release()
 
 
+def _baseline_rows(record, stamp):
+    """One line of the results file per fault, for the scorer."""
+    clean, frozen = record["clean"], freeze.manifest_hash()
+    with (RUNS / "results.jsonl").open("a", encoding="utf-8") as results:
+        for name, seen in record["faults"].items():
+            row = {key: seen[key] for key in ("noticed", "tests_noticed", "lint_noticed", "timed_out")}
+            row.update(run_id=f"A-{stamp}-{name}", arm="A", fault=name, freeze=frozen)
+            row.update({f"clean_{key}": clean[key] for key in ("test_exit", "lint_exit", "timed_out")})
+            results.write(json.dumps(row, sort_keys=True) + "\n")
+
+
 def main(argv=None):
     for number in (signal.SIGTERM, signal.SIGHUP):  # their default ends the runner with no clean-up at all
         signal.signal(number, _stop)
@@ -567,10 +584,19 @@ def main(argv=None):
     arm_a.add_argument("--workflow-commit", help="a commit or a name of one; default: origin/integration")
     args = parser.parse_args(argv)
     try:
-        name = f"{args.workflow_commit or 'origin/integration'}^{{commit}}"  # a name can move, the id cannot
-        commit = subprocess.run(
-            ["git", "rev-parse", "--verify", name], cwd=baseline.CHECKOUT if args.action == "baseline" else SUITE, capture_output=True, text=True, check=True
-        ).stdout.strip()
+        frozen = freeze.manifest()
+        if frozen:
+            freeze.verify()  # also for a job started by hand: changed files never make a counting run
+        commit = frozen["workflow_commit"] if frozen else None
+        if args.workflow_commit or not frozen:
+            name = f"{args.workflow_commit or 'origin/integration'}^{{commit}}"  # a name can move, the id cannot
+            where = baseline.CHECKOUT if args.action == "baseline" else SUITE
+            named = subprocess.run(
+                ["git", "rev-parse", "--verify", name], cwd=where, capture_output=True, text=True, check=True
+            ).stdout.strip()
+            if frozen and named != commit:
+                raise Refused(f"the suite is frozen at {commit}; {args.workflow_commit} is another commit")
+            commit = named
         if args.action == "baseline":
             run_baseline(commit, args)
             return 0
@@ -580,7 +606,7 @@ def main(argv=None):
             args.job, patch, args.arm, args.repeat, args.live,
             workflow_commit=commit, runs_dir=RUNS, uv_cache=args.uv_cache, seed=args.seed_defect,
         )  # fmt: skip
-    except (Refused, subprocess.CalledProcessError) as refused:  # a `git` call that fails comes before any session
+    except (Refused, freeze.Refused, subprocess.CalledProcessError) as refused:  # a `git` call that fails comes before any session
         print(f"refused: {refused}", file=sys.stderr)
         return 2
     print(run_dir)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py
index 546d4aa103..627eaee825 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py
@@ -4,7 +4,11 @@ import json
 import subprocess
 
 import freeze
+import judge
 import pytest
+import run
+from test_baseline import World
+from test_limits import command_line, job
 
 
 def _git(folder, *args):
@@ -97,3 +101,74 @@ def test_a_version_that_cannot_be_read_refuses_the_freeze(made, monkeypatch):
     monkeypatch.setattr(freeze, "_version", unreadable)
     assert freeze.main(["freeze", "--workflow-commit", "HEAD"]) == 2
     assert not freeze.MANIFEST.exists()
+
+
+# what `run.py` records about the freeze, and what it refuses because of it
+
+
+def _frozen(commit=None):
+    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=run.SUITE, capture_output=True, text=True, check=True)
+    commit = commit or head.stdout.strip()
+    freeze.MANIFEST.write_text(json.dumps({"workflow_commit": commit, "files": {}}))
+    return commit
+
+
+def _changed():
+    raise freeze.Refused("frozen-changed", "run.py")
+
+
+@pytest.mark.usefixtures("no_workflow_copy")
+@pytest.mark.parametrize("seed", [False, True])
+def test_a_run_carries_how_it_was_launched_and_a_crashed_one_keeps_it(tmp_path, seed):
+    _frozen()
+    run_dir, record = job(tmp_path, seed=seed, attempt=3, parallel=2)
+    started = json.loads((run_dir / "started.json").read_text())
+    wanted = {"manifest_sha256": freeze.manifest_hash(), "fault": None, "live": False, "attempt": 3, "parallel": 2}
+    wanted["seeded"] = seed
+    assert wanted.items() <= record.items() and wanted.items() <= started.items()
+    assert {"live": False, "parallel": 2, "seeded": seed}.items() <= judge.judge(run_dir).items()
+    (run_dir / "run.json").unlink()
+    crashed = judge.judge(run_dir)
+    assert crashed["outcome"] == "BROKEN" and crashed["freeze"] == freeze.manifest_hash()
+    assert (crashed["job"], crashed["arm"], crashed["live"], crashed["attempt"]) == ("J1", "B", False, 3)
+    assert (crashed["parallel"], crashed["seeded"]) == (2, seed)
+
+
+@pytest.mark.usefixtures("no_workflow_copy")
+def test_a_job_of_a_frozen_suite_uses_the_frozen_commit(tmp_path, monkeypatch):
+    commit = _frozen()
+    monkeypatch.setattr(freeze, "verify", lambda: None)
+    code, given = command_line(tmp_path, monkeypatch)
+    assert code == 0 and given["commit"] == commit
+
+
+@pytest.mark.parametrize("change, args, word", [(True, [], "frozen-changed"), (False, ["--workflow-commit", "HEAD"], "another")])
+def test_a_job_is_refused_on_changed_files_or_another_commit(tmp_path, monkeypatch, capsys, change, args, word):
+    _frozen("f" * 40)
+    monkeypatch.setattr(freeze, "verify", _changed if change else lambda: None)
+    code, given = command_line(tmp_path, monkeypatch, *args)
+    assert code == 2 and not given and not (tmp_path / "runs").exists()
+    assert word in capsys.readouterr().err
+
+
+@pytest.mark.parametrize("frozen", [False, True])
+def test_the_baseline_adds_one_record_per_fault(tmp_path, monkeypatch, frozen):
+    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "untidy"], "F2": ["a", "b"]})
+    if frozen:
+        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=world.repo, capture_output=True, text=True, check=True)
+        _frozen(head.stdout.strip())
+        monkeypatch.setattr(freeze, "verify", lambda: None)
+    assert world.main() == 0
+    rows = [json.loads(line) for line in (world.runs / "results.jsonl").read_text().splitlines()]
+    assert [(r["fault"], r["arm"], r["noticed"]) for r in rows] == [("F1", "A", True), ("F2", "A", False)]
+    assert rows[0]["run_id"].startswith("A-") and rows[0]["run_id"].endswith("-F1")
+    assert (rows[0]["clean_test_exit"], rows[0]["clean_lint_exit"], rows[0]["clean_timed_out"]) == (0, 0, [])
+    assert rows[0]["timed_out"] == [] and rows[0]["freeze"] == freeze.manifest_hash()
+
+
+def test_the_baseline_of_a_changed_frozen_suite_is_refused(tmp_path, monkeypatch, capsys):
+    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "b"]})
+    _frozen("f" * 40)
+    monkeypatch.setattr(freeze, "verify", _changed)
+    assert run.main(["baseline"]) == 2
+    assert "frozen-changed" in capsys.readouterr().err and not list(world.base.iterdir())
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py
index 9d5157b80b..b2d4549b19 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py
@@ -40,7 +40,7 @@ def edit(run, **changes):
 FIELDS = {
     "schema", "run_id", "arm", "job", "fault", "repeat", "attempt", "outcome", "reasons", "questions", "checks",
     "steps", "tokens", "seconds", "served", "freeze", "fault_loaded", "grader_model", "invalid_grader_replies",
-    "review_failed", "refused_edits", "nulls",
+    "review_failed", "refused_edits", "nulls", "live", "parallel", "seeded",
 }  # fmt: skip
 
 
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py
index 5d7e2dca1b..16da91e748 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py
@@ -17,7 +17,7 @@ pytestmark = pytest.mark.usefixtures("no_workflow_copy")
 FIELDS = {
     "run_id", "job", "fault", "arm", "repeat", "attempt", "workflow_commit", "manifest_sha256", "versions", "live",
     "uv_cache", "steps", "usd", "permission_refusals", "protected", "hidden_check", "seeded_defect",
-    "stale_lock_replaced", "parallel",
+    "stale_lock_replaced", "parallel", "seeded",
 }  # fmt: skip
 STEP_FIELDS = {
     "name", "command", "exit", "seconds", "limit_reached", "status", "reason", "usd", "turns", "permission_refusals",
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t2-red.md b/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t2-red.md
new file mode 100644
index 0000000000..7e41d78dcc
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t2-red.md
@@ -0,0 +1,128 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py -q -p no:cacheprovider
+exit code: 1
+result: fail
+complete: yes
+summary: kind=pytest kept=121 of=122 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Score-20261227-173046/t2-red-20261227T174109Z-076d8194.log sha256=076d819401be1c72cacde351c01b96882e8237596f69c204dc96d41e0b0c6e36 bytes=7962 lines=122 redactions=0
+@@ raw 2-122 sha256=3b3cc0c6ef7b65aff0937e929b36b1d969b6db02316a085c095af323f89e0857
+=================================== FAILURES ===================================
+___ test_a_run_carries_how_it_was_launched_and_a_crashed_one_keeps_it[False] ___
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:124: in test_a_run_carries_how_it_was_launched_and_a_crashed_one_keeps_it
+    run_dir, record = job(tmp_path, seed=seed, attempt=3, parallel=2)
+                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:31: in job
+    run_dir = run.run_job(
+E   TypeError: run_job() got an unexpected keyword argument 'attempt'
+___ test_a_run_carries_how_it_was_launched_and_a_crashed_one_keeps_it[True] ____
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:124: in test_a_run_carries_how_it_was_launched_and_a_crashed_one_keeps_it
+    run_dir, record = job(tmp_path, seed=seed, attempt=3, parallel=2)
+                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:31: in job
+    run_dir = run.run_job(
+E   TypeError: run_job() got an unexpected keyword argument 'attempt'
+_ test_a_job_is_refused_on_changed_files_or_another_commit[True-args0-frozen-changed] _
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:150: in test_a_job_is_refused_on_changed_files_or_another_commit
+    assert code == 2 and not given and not (tmp_path / "runs").exists()
+E   assert (0 == 2)
+----------------------------- Captured stdout call -----------------------------
+/tmp/pytest-of-coder/pytest-4927/test_a_job_is_refused_on_chang0/runs/J1-B-1-20261227T174104Z-3918
+_ test_a_job_is_refused_on_changed_files_or_another_commit[False-args1-another] _
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:150: in test_a_job_is_refused_on_changed_files_or_another_commit
+    assert code == 2 and not given and not (tmp_path / "runs").exists()
+E   assert (0 == 2)
+----------------------------- Captured stdout call -----------------------------
+/tmp/pytest-of-coder/pytest-4927/test_a_job_is_refused_on_chang1/runs/J1-B-1-20261227T174106Z-61c7
+______________ test_the_baseline_adds_one_record_per_fault[False] ______________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:162: in test_the_baseline_adds_one_record_per_fault
+    rows = [json.loads(line) for line in (world.runs / "results.jsonl").read_text().splitlines()]
+                                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
+    with self.open(mode='r', encoding=encoding, errors=errors) as f:
+         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: in open
+    return io.open(self, mode, buffering, encoding, errors, newline)
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+E   FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-4927/test_the_baseline_adds_one_rec0/runs/results.jsonl'
+----------------------------- Captured stdout call -----------------------------
+{
+  "workflow_commit": "74a4a146d8ed49ea8ab23de6e1f965fc607db553",
+  "test_command": "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python check.py",
+  "lint_command": "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python lint.py",
+  "replay_command": "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python replay.py",
+  "clean": {
+    "test_exit": 0,
+    "lint_exit": 0,
+    "timed_out": []
+  },
+  "faults": {
+    "F1": {
+      "tests_noticed": false,
+      "lint_noticed": true,
+      "noticed": true,
+      "failing": [],
+      "timed_out": []
+    },
+    "F2": {
+      "tests_noticed": false,
+      "lint_noticed": false,
+      "noticed": false,
+      "failing": [],
+      "timed_out": []
+    }
+  }
+}
+______________ test_the_baseline_adds_one_record_per_fault[True] _______________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:162: in test_the_baseline_adds_one_record_per_fault
+    rows = [json.loads(line) for line in (world.runs / "results.jsonl").read_text().splitlines()]
+                                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
+    with self.open(mode='r', encoding=encoding, errors=errors) as f:
+         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: in open
+    return io.open(self, mode, buffering, encoding, errors, newline)
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+E   FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-4927/test_the_baseline_adds_one_rec1/runs/results.jsonl'
+----------------------------- Captured stdout call -----------------------------
+{
+  "workflow_commit": "74a4a146d8ed49ea8ab23de6e1f965fc607db553",
+  "test_command": "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python check.py",
+  "lint_command": "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python lint.py",
+  "replay_command": "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python replay.py",
+  "clean": {
+    "test_exit": 0,
+    "lint_exit": 0,
+    "timed_out": []
+  },
+  "faults": {
+    "F1": {
+      "tests_noticed": false,
+      "lint_noticed": true,
+      "noticed": true,
+      "failing": [],
+      "timed_out": []
+    },
+    "F2": {
+      "tests_noticed": false,
+      "lint_noticed": false,
+      "noticed": false,
+      "failing": [],
+      "timed_out": []
+    }
+  }
+}
+____________ test_the_baseline_of_a_changed_frozen_suite_is_refused ____________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:174: in test_the_baseline_of_a_changed_frozen_suite_is_refused
+    assert "frozen-changed" in capsys.readouterr().err and not list(world.base.iterdir())
+E   assert ('frozen-changed' in "refused: Command '['git', 'rev-parse', '--verify', 'origin/integration^{commit}']' returned non-zero exit status 128.\n")
+E    +  where "refused: Command '['git', 'rev-parse', '--verify', 'origin/integration^{commit}']' returned non-zero exit status 128.\n" = CaptureResult(out='', err="refused: Command '['git', 'rev-parse', '--verify', 'origin/integration^{commit}']' returned non-zero exit status 128.\n").err
+E    +    where CaptureResult(out='', err="refused: Command '['git', 'rev-parse', '--verify', 'origin/integration^{commit}']' returned non-zero exit status 128.\n") = readouterr()
+E    +      where readouterr = <_pytest.capture.CaptureFixture object at 0x764657676090>.readouterr
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_a_run_carries_how_it_was_launched_and_a_crashed_one_keeps_it[False]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_a_run_carries_how_it_was_launched_and_a_crashed_one_keeps_it[True]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_a_job_is_refused_on_changed_files_or_another_commit[True-args0-frozen-changed]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_a_job_is_refused_on_changed_files_or_another_commit[False-args1-another]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_the_baseline_adds_one_record_per_fault[False]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_the_baseline_adds_one_record_per_fault[True]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_the_baseline_of_a_changed_frozen_suite_is_refused
+7 failed, 11 passed in 8.48s
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t2-test.md b/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t2-test.md
new file mode 100644
index 0000000000..7466602080
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t2-test.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_proof_note.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=7 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Score-20261227-173046/t2-test-20261227T174313Z-9f3acf88.log sha256=9f3acf884b7a4bd774fdfb06401cfafd03e5a79f631ab58e42f8310971f87f22 bytes=512 lines=7 redactions=0
+@@ raw 7-7 sha256=afd9d9c3eccb6d0cfef641f3f74e38ded0116c7ae250d55d76924fcc415f9f75
+383 passed in 108.01s (0:01:48)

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
