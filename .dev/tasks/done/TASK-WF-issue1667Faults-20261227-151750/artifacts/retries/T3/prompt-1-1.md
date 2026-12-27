ba8709e2b2743ffae3cdfee35218481ceeaa52e3
Review one task for spec compliance.

Task brief: ## Task 3: Add `run.py baseline`

Depends on: Task 1

Add `baseline.py` and the action `baseline` of `run.py` with `--test-command` (default `make test`), `--lint-command` (default `make lint`), `--replay-command` (default `uv run --extra dev pytest`) and `--workflow-commit`. It first checks that all four patches apply to the commit, and stops before any command if one does not. It then makes five local clones under `/tmp` at that commit (none, F1 to F4), applies one patch in four of them, runs both commands in each and removes the clones. A failing test is a line `FAILED <id>` of the test output. A fault is noticed by the tests only when an id fails with the patch, not without it, fails again when the replay command runs that id alone, and passes when that command runs it alone in the unpatched clone (review finding F3); a test command that fails with no such line counts only if it passed without the patch and fails a second time. Lint notices only when it passes without the patch and fails with it. It writes one JSON record under `runs/` and prints it. No clone may exist while a job runs (review finding R2:F6): `baseline` holds the lock `runs/locks/baseline.lock` until its clones are removed and exits 2, before any clone, when another file is in `runs/locks/`; a job exits 2, before its job folder is made, when `baseline.lock` is there. Each takes its own lock before it looks for the other.

Acceptance criteria:
T3.AC1: With made-up commands over a made-up repository: a patch that does not apply stops the run with a non-zero exit before any command; a test that also fails without the patch is not noticed; a failure that does not repeat on replay is not noticed; a repeating new failure is noticed; a new lint failure is noticed; after a clean test run that exits early with an error and no `FAILED` line, an id that does not pass on replay without the patch is not noticed (review findings F3, R1:F11).
T3.AC2: The record holds, per fault, `tests_noticed`, `lint_noticed`, `noticed` and the failing ids, and the clean run's exit codes.
T3.AC3: No clone is left under the base folder, also when a command fails or the run is interrupted by an exception.
T3.AC4: Every command has a time limit, and a command that runs past it counts as not noticed and is named in the record. The limit is 60 minutes (not measured); past it, and also when `baseline` is interrupted or fails, the command's whole process group is killed, and tests see that the child process of a timed-out and of an interrupted command is gone (review finding R2:F5).
T3.AC5: The code lines are counted again and written to `./artifacts/t3-size.md`; the total is at most 2,700.
T3.AC6: A made-up command sees `runs/locks/baseline.lock` while it runs, and after a refusal the refused side's own lock file is gone.
T3.AC7: With a job's lock file present `baseline` exits 2 with no clone, and with `baseline.lock` present `run.py job` exits 2 with no session; each message names the file (review finding R2:F6).
T3.AC8: `tests/test_baseline.py`, `tests/test_limits.py`, `tests/test_steps.py` (review finding R2:F6) pass; `./artifacts/t3-test.md` holds the summary.
T3.AC9: 
T3.AC10:  After merge
T3.AC11: 
T3.AC12: Part 7 proves each fault in one real session; part 8 runs `baseline` on the real commands.
Global constraints: - Scope. Only `.dev/eval-workspaces/exp-autonomy-suite/faults/`, `baseline.py` (new), `run.py` (only the command line and, for review finding R2:F6, the lock check of a job), `sandbox.py` (only the job environment) and `tests/` change, plus this package under `.dev/tasks/`. Nothing under `src/` or `.claude/` changes: a fault is a patch file, applied only to a private copy.
- No model, no network, no paid call. `baseline` is never run on `make test` or `make lint` here; every test gives it made-up commands and a made-up repository.
- Tests first: each new or changed test is seen failing before the change it covers. Run only the affected test files, `uv run pytest <files> -q -p no:cacheprovider`. No full repository test run.
- Size. Owner limit for the whole suite: 3,500 code lines (owner, chat, 05:39 UTC 2026-12-27: "1667 limit 3500"), counted as whole file lines of the code files, tests, `repo/`, patch and json files left out. Today 2,517. Estimate for this part: 140 (`baseline.py` 120, `run.py` 17, `sandbox.py` 3; raised for review findings R2:F5 and R2:F6), so about 2,660; hard cap 2,700, stop and tell the coordinator if it cannot fit. Parts 06 to 09, estimated, not measured: 380, 10, 40, 60, so about 3,150 in all.
- The plugin copy of the workflow was retired on integration (commit 6f1f7e73ba): a fault is applied to `src/superclaude/` only. The source's "and to its plugin copy" has nothing left to apply to.
- No follow-up issue is filed (owner, chat, 2026-12-27: "No follow up issues are to be filed anymore").
Start sha: ba8709e2b2743ffae3cdfee35218481ceeaa52e3
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/baseline.py b/.dev/eval-workspaces/exp-autonomy-suite/baseline.py
new file mode 100644
index 0000000000..70d7eb9415
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/baseline.py
@@ -0,0 +1,125 @@
+"""Arm A: would `make test` and `make lint` notice each patch of `faults/`? (issue 1667 part 05, FR-33)
+
+Clones of one commit under `/tmp`, one unpatched and one per patch; no model. The caller holds the lock
+that keeps jobs away while the clones exist.
+"""
+
+import contextlib
+import os
+import re
+import shlex
+import shutil
+import signal
+import subprocess
+import tempfile
+from pathlib import Path
+
+SUITE = Path(__file__).resolve().parent
+CHECKOUT = SUITE  # any folder of the repository to clone
+FAULTS = SUITE / "faults"
+BASE = Path("/tmp")
+TIMEOUT = 60 * 60  # seconds per command; not measured
+
+
+class BaselineError(Exception):
+    """Nothing was run: a clone or a patch failed."""
+
+
+def _git(cwd, *args):
+    done = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, errors="replace")
+    if done.returncode:
+        raise BaselineError(f"git {args[0]} in {cwd}: {done.stderr.strip()}")
+
+
+def _run(command, cwd):
+    """(exit code, or None past the time limit; output). The command's process group never outlives this."""
+    env = {name: value for name, value in os.environ.items() if name != "VIRTUAL_ENV"}
+    with tempfile.TemporaryFile("w+", errors="replace") as out:  # a child left behind cannot block a file
+        process = subprocess.Popen(command, cwd=cwd, env=env, stdout=out, stderr=out, start_new_session=True)
+        try:
+            code = process.wait(timeout=TIMEOUT)
+        except subprocess.TimeoutExpired:
+            code = None
+        finally:  # also when this run is interrupted
+            with contextlib.suppress(ProcessLookupError):
+                os.killpg(process.pid, signal.SIGKILL)
+            process.wait()
+        out.seek(0)
+        return code, out.read()
+
+
+class _Clone:
+    def __init__(self, folder, commit, patch=None):
+        self.folder, self.timed_out = folder, []
+        _git(CHECKOUT, "clone", "-q", "--no-checkout", str(_top()), str(folder))
+        _git(folder, "checkout", "-q", "--detach", commit)
+        _git(folder, "remote", "remove", "origin")  # nothing run here can reach the real checkout through it
+        if patch:
+            _git(folder, "apply", "--whitespace=nowarn", str(patch.resolve()))
+
+    def run(self, label, command):
+        code, output = _run(command, self.folder)
+        if code is None:
+            self.timed_out.append(label)
+        return code, output
+
+
+def _top():
+    done = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=CHECKOUT, capture_output=True, text=True)
+    return Path(done.stdout.strip())
+
+
+def _failed(output):
+    return set(re.findall(r"^FAILED (.+?)(?: - .*)?$", output, re.M))
+
+
+def _noticed(clean, faulty, commands, clean_test, clean_lint):
+    test, lint, replay = commands
+    code, output = faulty.run("test", test)
+    failing, tests_noticed = [], False
+    if code not in (0, None):
+        ids = _failed(output)
+        for name in sorted(ids - _failed(clean_test[1])):
+            # it must fail again alone, and pass alone without the patch
+            if faulty.run(f"replay {name}", [*replay, name])[0] not in (0, None):
+                if clean.run(f"replay {name}", [*replay, name])[0] == 0:
+                    failing.append(name)
+        tests_noticed = bool(failing)
+        if not ids and clean_test[0] == 0:
+            tests_noticed = faulty.run("test", test)[0] not in (0, None)
+    lint_noticed = faulty.run("lint", lint)[0] not in (0, None) and clean_lint == 0
+    return {
+        "tests_noticed": tests_noticed,
+        "lint_noticed": lint_noticed,
+        "noticed": tests_noticed or lint_noticed,
+        "failing": failing,
+        "timed_out": faulty.timed_out,
+    }
+
+
+def measure(commit, test_command, lint_command, replay_command):
+    """The record of five runs: one unpatched and one for each patch of `FAULTS`."""
+    commands = [shlex.split(text) for text in (test_command, lint_command, replay_command)]
+    patches = {path.parent.name: path for path in sorted(FAULTS.glob("*/fault.patch"))}
+    root = Path(tempfile.mkdtemp(prefix="baseline-", dir=BASE))
+    try:
+        clean = _Clone(root / "clean", commit)
+        for name, patch in patches.items():  # all of them, before any command
+            try:
+                _git(clean.folder, "apply", "--check", str(patch.resolve()))
+            except BaselineError as error:
+                raise BaselineError(f"the patch of {name} does not apply: {error}") from None
+        faulty = {name: _Clone(root / name, commit, patch) for name, patch in patches.items()}
+        clean_test = clean.run("test", commands[0])
+        clean_lint = clean.run("lint", commands[1])[0]
+        faults = {name: _noticed(clean, clone, commands, clean_test, clean_lint) for name, clone in faulty.items()}
+        return {
+            "workflow_commit": commit,
+            "test_command": test_command,
+            "lint_command": lint_command,
+            "replay_command": replay_command,
+            "clean": {"test_exit": clean_test[0], "lint_exit": clean_lint, "timed_out": clean.timed_out},
+            "faults": faults,
+        }
+    finally:
+        shutil.rmtree(root, ignore_errors=True)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/run.py b/.dev/eval-workspaces/exp-autonomy-suite/run.py
index bf3d14c3b9..e65867b93c 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/run.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/run.py
@@ -25,6 +25,7 @@ import traceback
 from datetime import datetime, timezone
 from pathlib import Path
 
+import baseline
 import sandbox
 import yaml
 
@@ -54,6 +55,7 @@ SEEDED = (  # two criteria that cannot both hold, for the forced repair run
     "- The command exits with code 0 on an empty shelf.",
     "- The command exits with code 3 on an empty shelf.",
 )
+BASELINE_LOCK = "baseline.lock"
 UNUSED_PROXY = "http://127.0.0.1:9"  # written into the settings of a run that contacts no model
 PLAN_COMMAND = "/sc:workflow ISSUE.md --unattended --depth quick --report-dir .dev/job/1-plan"
 
@@ -463,6 +465,9 @@ def run_job(
     lock = Lock(Path(runs_dir) / "locks" / f"{job}-{arm}-{repeat}.lock")
     with contextlib.ExitStack() as at_the_end:
         at_the_end.callback(lock.release)
+        held = lock.path.parent / BASELINE_LOCK  # looked for after this cell's own lock is taken
+        if held.exists():
+            raise Refused(f"a baseline holds {held}")
         proxy_url, proxy_log = UNUSED_PROXY, None
         with contextlib.ExitStack() as after_the_sessions:
             try:
@@ -517,6 +522,24 @@ def _stop(number, frame):
     raise SystemExit(128 + number)  # an exception, so that the clean-up of `run_job` runs
 
 
+def run_baseline(commit, args):
+    """`baseline.measure` with no job running: it takes its lock, then looks for any other."""
+    lock = Lock(RUNS / "locks" / BASELINE_LOCK)
+    try:
+        others = sorted(path for path in lock.path.parent.iterdir() if path != lock.path)
+        if others:
+            raise Refused(f"a job holds {others[0]}")
+        try:
+            record = baseline.measure(commit, args.test_command, args.lint_command, args.replay_command)
+        except baseline.BaselineError as error:
+            raise Refused(str(error)) from error
+        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
+        write_json_atomic(RUNS / f"baseline-{stamp}-{secrets.token_hex(2)}.json", record)
+        print(json.dumps(record, indent=2))
+    finally:
+        lock.release()
+
+
 def main(argv=None):
     for number in (signal.SIGTERM, signal.SIGHUP):  # their default ends the runner with no clean-up at all
         signal.signal(number, _stop)
@@ -527,7 +550,8 @@ def main(argv=None):
         return text
 
     parser = argparse.ArgumentParser(prog="run.py", description="Run one whole issue job with no person present.")
-    job = parser.add_subparsers(dest="action", required=True).add_parser("job", help="run one job")
+    actions = parser.add_subparsers(dest="action", required=True)
+    job = actions.add_parser("job", help="run one job")
     job.add_argument("--job", required=True, type=word, choices=sorted(p.name for p in JOBS.iterdir() if p.is_dir()))
     job.add_argument("--patch", type=Path, action="append", help="one fault patch for the workflow copy")
     job.add_argument("--repeat", type=int, default=1)
@@ -536,12 +560,20 @@ def main(argv=None):
     job.add_argument("--uv-cache", type=Path, help="a package cache to copy into the job folder")
     job.add_argument("--seed-defect", action="store_true", help="add two criteria that contradict each other to the plan")
     job.add_argument("--live", action="store_true", help="use the real claude and a model; without it, a fake")
+    arm_a = actions.add_parser("baseline", help="would the tests and lint notice each patch of faults/?")
+    arm_a.add_argument("--test-command", default="make test")
+    arm_a.add_argument("--lint-command", default="make lint")
+    arm_a.add_argument("--replay-command", default="uv run --extra dev pytest")
+    arm_a.add_argument("--workflow-commit", help="a commit or a name of one; default: origin/integration")
     args = parser.parse_args(argv)
     try:
         name = f"{args.workflow_commit or 'origin/integration'}^{{commit}}"  # a name can move, the id cannot
         commit = subprocess.run(
-            ["git", "rev-parse", "--verify", name], cwd=SUITE, capture_output=True, text=True, check=True
+            ["git", "rev-parse", "--verify", name], cwd=baseline.CHECKOUT if args.action == "baseline" else SUITE, capture_output=True, text=True, check=True
         ).stdout.strip()
+        if args.action == "baseline":
+            run_baseline(commit, args)
+            return 0
         # two are passed on as two, so that the build refuses them instead of one replacing the other
         patch = args.patch[0] if len(args.patch or []) == 1 else args.patch
         run_dir = run_job(
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py
new file mode 100644
index 0000000000..60a6a4dc05
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py
@@ -0,0 +1,197 @@
+"""`run.py baseline`: would the ordinary tests and lint notice each patch? (issue 1667 part 05, FR-33)
+
+Every test here runs made-up commands over a made-up repository: the real ones are not run before the freeze.
+"""
+
+import difflib
+import json
+import signal
+import subprocess
+import sys
+import time
+
+import baseline
+import pytest
+import run
+from test_limits import command_line
+
+# `state.txt` of the made-up repository decides what the made-up commands find
+CHECK = """import sys
+state = open("state.txt").read().split()
+if "early" in state:
+    sys.exit(2)
+failing = [w.split(":")[1] for w in state if w.startswith(("test:", "flaky:"))]
+for name in failing:
+    print(f"FAILED t.py::{name} - made up")
+sys.exit(1 if failing else 0)
+"""
+REPLAY = """import sys
+sys.exit(1 if "test:" + sys.argv[1].split("::")[1] in open("state.txt").read().split() else 0)
+"""
+LINT = """import sys
+sys.exit(1 if "untidy" in open("state.txt").read().split() else 0)
+"""
+
+
+def patch_text(old, new):
+    before, after = ([f"{word}\n" for word in words] for words in (old, new))
+    return "".join(difflib.unified_diff(before, after, "a/state.txt", "b/state.txt"))
+
+
+class World:
+    def __init__(self, tmp_path, monkeypatch, clean, patched):
+        self.repo, self.base, self.runs = tmp_path / "repo", tmp_path / "base", tmp_path / "runs"
+        faults = tmp_path / "faults"
+        self.repo.mkdir()
+        self.base.mkdir()
+        for name, text in (("check.py", CHECK), ("replay.py", REPLAY), ("lint.py", LINT)):
+            (self.repo / name).write_text(text)
+        (self.repo / "state.txt").write_text("".join(f"{word}\n" for word in clean))
+        for args in (("init", "-q"), ("add", "-A"), ("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "x")):
+            subprocess.run(["git", *args], cwd=self.repo, check=True)
+        for name, words in patched.items():
+            (faults / name).mkdir(parents=True)
+            (faults / name / "fault.patch").write_text(patch_text(clean, words))
+        monkeypatch.setattr(baseline, "CHECKOUT", self.repo)
+        monkeypatch.setattr(baseline, "FAULTS", faults)
+        monkeypatch.setattr(baseline, "BASE", self.base)
+        monkeypatch.setattr(run, "RUNS", self.runs)
+
+    def main(self, test=None, lint=None):
+        python = sys.executable
+        return run.main(
+            ["baseline", "--workflow-commit", "HEAD", "--replay-command", f"{python} replay.py",
+             "--test-command", test or f"{python} check.py", "--lint-command", lint or f"{python} lint.py"]
+        )  # fmt: skip
+
+    def record(self):
+        [path] = self.runs.glob("baseline-*.json")
+        return json.loads(path.read_text())
+
+
+def gone(pid):
+    for _ in range(50):
+        try:
+            with open(f"/proc/{pid}/stat") as stat:
+                if stat.read().rsplit(")", 1)[1].split()[0] == "Z":
+                    return True
+        except FileNotFoundError:
+            return True
+        time.sleep(0.1)
+    return False
+
+
+def test_only_a_new_failure_that_repeats_is_noticed(tmp_path, monkeypatch):
+    clean = ["test:old"]
+    world = World(
+        tmp_path,
+        monkeypatch,
+        clean,
+        {
+            "F1": [*clean, "test:new"],
+            "F2": [*clean, "flaky:once"],
+            "F3": [*clean, "harmless"],
+            "F4": [*clean, "untidy"],
+        },
+    )
+    assert world.main() == 0
+    record = world.record()
+    assert record["clean"] == {"test_exit": 1, "lint_exit": 0, "timed_out": []}
+    said = {name: (f["tests_noticed"], f["lint_noticed"], f["noticed"]) for name, f in record["faults"].items()}
+    assert said == {
+        "F1": (True, False, True),
+        "F2": (False, False, False),
+        "F3": (False, False, False),
+        "F4": (False, True, True),
+    }
+    assert record["faults"]["F1"]["failing"] == ["t.py::new"]
+    assert not list(world.base.iterdir()) and not list((world.runs / "locks").iterdir())
+
+
+@pytest.mark.parametrize(
+    "clean,patched,noticed",
+    [
+        (["early", "test:x"], ["test:x"], False),  # the clean run stopped early, so no pass of `x` was seen
+        (["ok"], ["ok", "early"], True),  # fails with no FAILED line, twice, and passed without the patch
+    ],
+)
+def test_a_run_with_no_failure_line(tmp_path, monkeypatch, clean, patched, noticed):
+    world = World(tmp_path, monkeypatch, clean, {"F1": patched})
+    assert world.main() == 0
+    assert world.record()["faults"]["F1"]["tests_noticed"] is noticed
+
+
+def test_a_patch_that_does_not_apply_stops_before_any_command(tmp_path, monkeypatch, capsys):
+    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "b"]})
+    (baseline.FAULTS / "F2").mkdir()
+    (baseline.FAULTS / "F2/fault.patch").write_text(patch_text(["not", "there"], ["at", "all"]))
+    ran = tmp_path / "ran"
+    assert world.main(test=f"touch {ran}", lint=f"touch {ran}") == 2
+    assert "F2" in capsys.readouterr().err
+    assert not ran.exists() and not list(world.base.iterdir())
+    assert not list((world.runs / "locks").iterdir())
+
+
+def waiting(tmp_path):
+    """A command that starts a child, writes its process id and waits for it."""
+    pid = tmp_path / "pid"
+    return pid, f"sh -c 'sleep 60 & echo $! > {pid}; wait'"
+
+
+def test_a_command_past_its_time_is_not_noticed_and_leaves_no_child(tmp_path, monkeypatch):
+    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "untidy"]})
+    monkeypatch.setattr(baseline, "TIMEOUT", 2)
+    pid, command = waiting(tmp_path)
+    assert world.main(lint=command) == 0
+    record = world.record()
+    assert record["clean"]["timed_out"] == record["faults"]["F1"]["timed_out"] == ["lint"]
+    assert record["faults"]["F1"]["noticed"] is False
+    assert gone(int(pid.read_text()))
+
+
+def test_an_interrupted_run_leaves_no_child_no_clone_and_no_lock(tmp_path, monkeypatch):
+    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "b"]})
+    pid, command = waiting(tmp_path)
+
+    def stop(*_):
+        raise KeyboardInterrupt
+
+    before = signal.signal(signal.SIGALRM, stop)
+    try:
+        signal.alarm(3)
+        with pytest.raises(KeyboardInterrupt):
+            world.main(test=command)
+    finally:
+        signal.alarm(0)
+        signal.signal(signal.SIGALRM, before)
+    assert gone(int(pid.read_text()))
+    assert not list(world.base.iterdir()) and not list((world.runs / "locks").iterdir())
+
+
+def test_the_baseline_holds_its_lock_while_a_command_runs(tmp_path, monkeypatch):
+    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "b"]})
+    assert world.main(lint=f"test -e {world.runs}/locks/baseline.lock") == 0
+    assert world.record()["clean"]["lint_exit"] == 0
+
+
+def test_a_job_lock_stops_the_baseline(tmp_path, monkeypatch, capsys):
+    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "b"]})
+    held = world.runs / "locks/J1-B-1.lock"
+    held.parent.mkdir(parents=True)
+    held.write_text("{}")
+    assert world.main() == 2
+    assert str(held) in capsys.readouterr().err
+    assert not list(world.base.iterdir())
+    assert list(held.parent.iterdir()) == [held]
+
+
+def test_the_baseline_lock_stops_a_job(tmp_path, monkeypatch, capsys):
+    held = tmp_path / "runs/locks/baseline.lock"
+    held.parent.mkdir(parents=True)
+    held.write_text("{}")
+    started = []
+    monkeypatch.setattr(run, "run_steps", lambda *args, **kwargs: started.append(args))
+    code, given = command_line(tmp_path, monkeypatch, "--workflow-commit", "HEAD")
+    assert (code, started, given) == (2, [], {})
+    assert str(held) in capsys.readouterr().err
+    assert list(held.parent.iterdir()) == [held]
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Faults-20261227-151750/artifacts/t3-red.md b/.dev/tasks/to-do/TASK-WF-issue1667Faults-20261227-151750/artifacts/t3-red.md
new file mode 100644
index 0000000000..9dd61f4d31
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Faults-20261227-151750/artifacts/t3-red.md
@@ -0,0 +1,22 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py -q -p no:cacheprovider
+exit code: 2
+result: fail
+complete: yes
+summary: kind=pytest kept=15 of=16 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Faults-20261227-151750/t3-red-20261227T153957Z-8f5ece8c.log sha256=8f5ece8cece5a6ca447af133028fbee0c1855da3d586e0ee5c9a54c0ad3d901b bytes=1059 lines=16 redactions=0
+@@ raw 2-16 sha256=3c0a0b4857458a76b7413d2e70f41840b804823802d20688ecd02ef0261ceacf
+==================================== ERRORS ====================================
+_ ERROR collecting .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py _
+ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py'.
+Hint: make sure your test modules/packages have valid Python names.
+Traceback:
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py:90: in import_module
+    return _bootstrap._gcd_import(name[level:], package, level)
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:13: in <module>
+    import baseline
+E   ModuleNotFoundError: No module named 'baseline'
+=========================== short test summary info ============================
+ERROR .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py
+!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
+1 error in 0.13s
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Faults-20261227-151750/artifacts/t3-size.md b/.dev/tasks/to-do/TASK-WF-issue1667Faults-20261227-151750/artifacts/t3-size.md
new file mode 100644
index 0000000000..413cd31719
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Faults-20261227-151750/artifacts/t3-size.md
@@ -0,0 +1,21 @@
+# Code lines of the suite after part 05
+
+```
+  591 run.py
+  341 sandbox.py
+  406 probe_grader.py
+  167 standin/claude
+   20 conftest.py
+  651 judge.py
+   48 jobs/common.py
+  125 baseline.py
+   58 jobs/J1/hidden_check.py
+   38 jobs/J2/hidden_check.py
+   48 jobs/J3/hidden_check.py
+   81 jobs/J4/hidden_check.py
+   40 jobs/J5/hidden_check.py
+   65 jobs/J6/hidden_check.py
+ 2679 total
+```
+
+Cap for this part: 2,700; owner limit for the suite: 3,500. Tests, repo/ and patch files are not counted.
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Faults-20261227-151750/artifacts/t3-test.md b/.dev/tasks/to-do/TASK-WF-issue1667Faults-20261227-151750/artifacts/t3-test.md
new file mode 100644
index 0000000000..3495e775ed
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Faults-20261227-151750/artifacts/t3-test.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_proof_note.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=3 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Faults-20261227-151750/t3-test-20261227T154222Z-1f423a12.log sha256=1f423a120ea2c28127cc2062032f5cb8337087d4e220bad2ceb08b83de343d45 bytes=190 lines=3 redactions=0
+@@ raw 3-3 sha256=1cb3fd880740f29a58ec1be9f446c04d030673d5537c6ebeb527caaa0a900762
+95 passed in 69.14s (0:01:09)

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
