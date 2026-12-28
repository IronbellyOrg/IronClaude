67899e8fa3d9ac762e5a752d6cea9f559c4c69c3
Review one task for spec compliance.

Task brief: ## Task 1: Let arm A's copies be prepared as CI prepares them

In `baseline.measure`, every clone (the clean one and each fault's) runs `make sync-dev` before its commands, and every command of every clone runs with `PYTEST_ADDOPTS` set outright (an inherited value is replaced, not added to) to leave out exactly the two tests named above. A failed preparation raises `BaselineError`. The baseline record names the preparation and the tests left out, and `PLAN.md` states both under differences from live use, with why: the specification (FR-33) did not take `make sync-dev`, and without it the clean copy fails. The patch of a fault is applied before `sync-dev`, so the fault reaches `.claude/` too. The preparation command is a parameter with that default, so tests (`tests/test_baseline.py`, and the made-up record in `tests/test_freeze.py`) use a made-up one; a record made with another preparation or other tests left out is marked custom, like one made with other commands, and never counts. `run.py baseline --clean-only` makes only the unpatched clone, prepares it, runs the two real commands, prints their exit codes and writes no record and no result line, so the clean copy can be tried before the freeze without running any patched copy (FR-33).

Acceptance criteria:
T1.AC1: A made-up preparation runs in the clean clone and in every fault clone, after the patch and before the first command.
T1.AC2: A preparation that fails gives `BaselineError`, no record and no clone left.
T1.AC3: `--clean-only` makes no patched clone and writes nothing; it exits 1 unless both commands exit 0.
T1.AC4: Every command sees `PYTEST_ADDOPTS` holding exactly the two deselections, also when the caller's environment holds another value, and the record lists them.
T1.AC5: `tests/test_baseline.py` passes; `./artifacts/t1-test.md` holds the summary.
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
Start sha: 67899e8fa3d9ac762e5a752d6cea9f559c4c69c3
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/PLAN.md b/.dev/eval-workspaces/exp-autonomy-suite/PLAN.md
index 797a276e6e..1938fd3752 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/PLAN.md
+++ b/.dev/eval-workspaces/exp-autonomy-suite/PLAN.md
@@ -40,6 +40,8 @@ A step ends at 30 minutes (plan), 20 minutes (review) or 45 minutes (build); a j
 
 At most 2 plan reviews; hooks are left out; the graders run on Haiku 5.5; planning depth is quick; at most two jobs run at once, and each record says how many (`parallel`).
 
+In arm A every clone, clean and faulty, runs `make sync-dev` first, as CI does: the specification (FR-33) did not take that step, and without it the clean clone fails its tests. Two tests are left out in every clone alike: `test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message`, which needs the real `claude` program, and `test_p_bleed_runs_at_most_3_calls_at_once`, a timing test that fails on a busy machine. A baseline measured with other commands, another preparation or other tests left out does not count.
+
 ## What the numbers can and cannot show
 
 They show whether these four faults are caught by whole jobs, on these six small jobs, at this workflow commit. They do not show how often a fault of another kind is caught, how the workflow does on a large repository, or anything about another model or a later commit. Three repeats give no useful error bar.
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/baseline.py b/.dev/eval-workspaces/exp-autonomy-suite/baseline.py
index 194d3a14e1..1aefbb783d 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/baseline.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/baseline.py
@@ -20,6 +20,11 @@ FAULTS = SUITE / "faults"
 NAMES = ("F1", "F2", "F3", "F4")
 BASE = Path("/tmp")
 TIMEOUT = 60 * 60  # seconds per command; not measured
+PREPARE = "make sync-dev"  # as CI does before its tests; without it a clean clone fails them
+DESELECTED = (  # in every clone alike: one needs the real CLI, the other is a timing test that fails on a busy machine
+    "tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message",
+    "tests/review/test_review_handoff_eval_stages.py::test_p_bleed_runs_at_most_3_calls_at_once",
+)
 
 
 class BaselineError(Exception):
@@ -35,6 +40,7 @@ def _git(cwd, *args):
 def _run(command, cwd):
     """(exit code, or None past the time limit; output). The command's process group never outlives this."""
     env = {name: value for name, value in os.environ.items() if name != "VIRTUAL_ENV"}
+    env["PYTEST_ADDOPTS"] = " ".join(f"--deselect {name}" for name in DESELECTED)  # replaces the caller's
     with tempfile.TemporaryFile("w+", errors="replace") as out:  # a child left behind cannot block a file
         process = subprocess.Popen(command, cwd=cwd, env=env, stdout=out, stderr=out, start_new_session=True)
         try:
@@ -50,13 +56,16 @@ def _run(command, cwd):
 
 
 class _Clone:
-    def __init__(self, folder, commit, patch=None):
+    def __init__(self, folder, commit, prepare, patch=None):
         self.folder, self.timed_out = folder, []
         _git(CHECKOUT, "clone", "-q", "--no-checkout", str(_top()), str(folder))
         _git(folder, "checkout", "-q", "--detach", commit)
         _git(folder, "remote", "remove", "origin")  # nothing run here can reach the real checkout through it
         if patch:
             _git(folder, "apply", "--whitespace=nowarn", str(patch.resolve()))
+        code, output = _run(shlex.split(prepare), folder)
+        if code != 0:
+            raise BaselineError(f"the preparation of {folder.name} ended with {code}: {output[-500:]}")
 
     def run(self, label, command):
         code, output = _run(command, self.folder)
@@ -98,22 +107,22 @@ def _noticed(clean, faulty, commands, clean_test, clean_lint):
     }
 
 
-def measure(commit, test_command, lint_command, replay_command):
-    """The record of five runs: one unpatched and one for each patch of `FAULTS`."""
+def measure(commit, test_command, lint_command, replay_command, prepare_command=PREPARE, names=None):
+    """The record of five runs: one unpatched and one for each patch of `FAULTS`; `names=()` runs the first only."""
     commands = [shlex.split(text) for text in (test_command, lint_command, replay_command)]
-    patches = {name: FAULTS / name / "fault.patch" for name in NAMES}
+    patches = {name: FAULTS / name / "fault.patch" for name in (NAMES if names is None else names)}
     missing = [name for name, path in patches.items() if not path.is_file()]
     if missing:  # a record of fewer patches would read as a whole one
         raise BaselineError(f"no patch for {', '.join(missing)}")
     root = Path(tempfile.mkdtemp(prefix="baseline-", dir=BASE))
     try:
-        clean = _Clone(root / "clean", commit)
+        clean = _Clone(root / "clean", commit, prepare_command)
         for name, patch in patches.items():  # all of them, before any command
             try:
                 _git(clean.folder, "apply", "--check", str(patch.resolve()))
             except BaselineError as error:
                 raise BaselineError(f"the patch of {name} does not apply: {error}") from None
-        faulty = {name: _Clone(root / name, commit, patch) for name, patch in patches.items()}
+        faulty = {name: _Clone(root / name, commit, prepare_command, patch) for name, patch in patches.items()}
         clean_test = clean.run("test", commands[0])
         clean_lint = clean.run("lint", commands[1])[0]
         faults = {name: _noticed(clean, clone, commands, clean_test, clean_lint) for name, clone in faulty.items()}
@@ -122,6 +131,8 @@ def measure(commit, test_command, lint_command, replay_command):
             "test_command": test_command,
             "lint_command": lint_command,
             "replay_command": replay_command,
+            "prepare_command": prepare_command,
+            "deselected": list(DESELECTED),
             "clean": {"test_exit": clean_test[0], "lint_exit": clean_lint, "timed_out": clean.timed_out},
             "faults": faults,
         }
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/run.py b/.dev/eval-workspaces/exp-autonomy-suite/run.py
index a8d3aae4fc..39412ffe63 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/run.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/run.py
@@ -58,7 +58,7 @@ SEEDED = (  # two criteria that cannot both hold, for the forced repair run
     "- The command exits with code 3 on an empty shelf.",
 )
 BASELINE_LOCK = "baseline.lock"
-BASELINE_COMMANDS = ("make test", "make lint", "uv run --extra dev pytest")  # test, lint, replay of one test
+BASELINE_COMMANDS = ("make test", "make lint", "uv run --extra dev pytest", baseline.PREPARE)  # test, lint, replay, prepare
 UNUSED_PROXY = "http://127.0.0.1:9"  # written into the settings of a run that contacts no model
 PLAN_COMMAND = "/sc:workflow ISSUE.md --unattended --depth quick --report-dir .dev/job/1-plan"
 
@@ -567,9 +567,15 @@ def run_baseline(commit, args):
     """`baseline.measure` with no job running."""
     with no_job_running():
         try:
-            record = baseline.measure(commit, args.test_command, args.lint_command, args.replay_command)
+            record = baseline.measure(
+                commit, args.test_command, args.lint_command, args.replay_command, args.prepare_command,
+                names=() if args.clean_only else None,
+            )  # fmt: skip
         except baseline.BaselineError as error:
             raise Refused(str(error)) from error
+        if args.clean_only:  # the unpatched clone alone, to try it before the freeze: nothing is written
+            print(json.dumps(record["clean"]))
+            return 0 if record["clean"] == {"test_exit": 0, "lint_exit": 0, "timed_out": []} else 1
         stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
         write_json_atomic(RUNS / f"baseline-{stamp}-{secrets.token_hex(2)}.json", record)
         _baseline_rows(record, stamp)
@@ -578,7 +584,7 @@ def run_baseline(commit, args):
 
 def _baseline_rows(record, stamp):
     """One line of the results file per fault, for the scorer."""
-    clean, frozen, custom = record["clean"], freeze.manifest_hash(), tuple(record[f"{key}_command"] for key in ("test", "lint", "replay")) != BASELINE_COMMANDS
+    clean, frozen, custom = record["clean"], freeze.manifest_hash(), tuple(record[f"{key}_command"] for key in ("test", "lint", "replay", "prepare")) != BASELINE_COMMANDS or record["deselected"] != list(baseline.DESELECTED)
     with (RUNS / "results.jsonl").open("a", encoding="utf-8") as results:
         for name, seen in record["faults"].items():
             row = {key: seen[key] for key in ("noticed", "tests_noticed", "lint_noticed", "timed_out")}
@@ -619,6 +625,8 @@ def main(argv=None):
     arm_a.add_argument("--test-command", default=BASELINE_COMMANDS[0])
     arm_a.add_argument("--lint-command", default=BASELINE_COMMANDS[1])
     arm_a.add_argument("--replay-command", default=BASELINE_COMMANDS[2])
+    arm_a.add_argument("--prepare-command", default=BASELINE_COMMANDS[3], help="run in every clone before its commands")
+    arm_a.add_argument("--clean-only", action="store_true", help="only the unpatched clone; exit 1 unless both pass")
     arm_a.add_argument("--workflow-commit", help="a commit or a name of one; default: origin/integration")
     args = parser.parse_args(argv)
     try:
@@ -638,8 +646,7 @@ def main(argv=None):
                 raise Refused(f"the suite is frozen at {commit}; {args.workflow_commit} is another commit")
             commit = named
         if args.action == "baseline":
-            run_baseline(commit, args)
-            return 0
+            return run_baseline(commit, args) or 0
         if args.action == "known-good":
             return run_known_good(commit)
         # two are passed on as two, so that the build refuses them instead of one replacing the other
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py
index aa05ac125f..a5c8025da2 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py
@@ -58,10 +58,11 @@ class World:
         monkeypatch.setattr(baseline, "BASE", self.base)
         monkeypatch.setattr(run, "RUNS", self.runs)
 
-    def main(self, test=None, lint=None):
+    def main(self, test=None, lint=None, prepare="true", more=()):
         python = sys.executable
         return run.main(
             ["baseline", "--workflow-commit", "HEAD", "--replay-command", f"{python} replay.py",
+             "--prepare-command", prepare, *more,
              "--test-command", test or f"{python} check.py", "--lint-command", lint or f"{python} lint.py"]
         )  # fmt: skip
 
@@ -207,3 +208,43 @@ def test_the_baseline_lock_stops_a_job(tmp_path, monkeypatch, capsys):
     assert (code, started, given) == (2, [], {})
     assert str(held) in capsys.readouterr().err
     assert list(held.parent.iterdir()) == [held]
+
+
+def test_every_clone_is_prepared_after_its_patch_and_before_its_commands(tmp_path, monkeypatch):
+    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "untidy"]})
+    seen = tmp_path / "seen"
+    note = f"sh -c 'cat state.txt >> {seen}; echo ready > prepared.txt'"
+    lint = f"sh -c 'test -f prepared.txt && {sys.executable} lint.py'"
+    assert world.main(prepare=note, lint=lint) == 0
+    assert seen.read_text().split() == ["a", "a", "untidy"]  # the clean clone, then the patched one
+    record = world.record()
+    assert record["clean"]["lint_exit"] == 0 and record["faults"]["F1"]["lint_noticed"] is True
+    assert record["prepare_command"] == note and record["deselected"] == list(baseline.DESELECTED)
+
+
+def test_a_preparation_that_fails_leaves_no_record_and_no_clone(tmp_path, monkeypatch, capsys):
+    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "b"]})
+    assert world.main(prepare="false") == 2
+    assert "preparation" in capsys.readouterr().err
+    assert not list(world.base.iterdir()) and not list(world.runs.glob("baseline-*.json"))
+
+
+def test_the_tests_left_out_replace_what_the_caller_had(tmp_path, monkeypatch):
+    world = World(tmp_path, monkeypatch, ["a"], {"F1": ["a", "b"]})
+    monkeypatch.setenv("PYTEST_ADDOPTS", "-k nothing")
+    seen = tmp_path / "addopts"
+    assert world.main(lint=f"sh -c 'echo \"$PYTEST_ADDOPTS\" > {seen}'") == 0
+    assert seen.read_text().split() == [word for name in baseline.DESELECTED for word in ("--deselect", name)]
+    assert len(baseline.DESELECTED) == 2
+    for name in baseline.DESELECTED:  # a wrong name would be ignored by pytest without a word
+        path, test = name.split("::")
+        assert f"def {test}(" in (run.SUITE.parents[2] / path).read_text()
+
+
+@pytest.mark.parametrize("state, code", [(["a"], 0), (["test:x"], 1), (["untidy"], 1)])
+def test_clean_only_runs_the_unpatched_clone_and_writes_nothing(tmp_path, monkeypatch, state, code):
+    world = World(tmp_path, monkeypatch, state, {})
+    monkeypatch.setattr(baseline, "NAMES", ("F1",))  # no patch is read
+    assert world.main(more=["--clean-only"]) == code
+    assert not list(world.base.iterdir())
+    assert not list(world.runs.glob("baseline-*.json")) and not (world.runs / "results.jsonl").exists()
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py
index 5d5a1bdd99..4fee3b74aa 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py
@@ -3,6 +3,7 @@
 import json
 import subprocess
 
+import baseline
 import freeze
 import judge
 import pytest
@@ -174,12 +175,15 @@ def test_the_baseline_of_a_changed_frozen_suite_is_refused(tmp_path, monkeypatch
     assert "frozen-changed" in capsys.readouterr().err and not list(world.base.iterdir())
 
 
-@pytest.mark.parametrize("test_command, custom", [("make test", False), ("true", True)])
-def test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones(tmp_path, monkeypatch, test_command, custom):
+@pytest.mark.parametrize(
+    "test_command, prepare, custom", [("make test", "make sync-dev", False), ("true", "make sync-dev", True), ("make test", "true", True)]
+)
+def test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones(tmp_path, monkeypatch, test_command, prepare, custom):
     monkeypatch.setattr(run, "RUNS", tmp_path)
     seen = {key: False for key in ("noticed", "tests_noticed", "lint_noticed", "timed_out")}
     record = {
         "test_command": test_command, "lint_command": "make lint", "replay_command": "uv run --extra dev pytest",
+        "prepare_command": prepare, "deselected": list(baseline.DESELECTED),
         "clean": {"test_exit": 0, "lint_exit": 0, "timed_out": []}, "faults": {"F1": seen},
     }  # fmt: skip
     run._baseline_rows(record, "stamp")
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t1-red.md b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t1-red.md
new file mode 100644
index 0000000000..0ec6d91a85
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t1-red.md
@@ -0,0 +1,367 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py -q -p no:cacheprovider
+exit code: 1
+result: fail
+complete: yes
+summary: kind=pytest kept=360 of=361 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t1-red-20261227T203029Z-4700a8b0.log sha256=4700a8b07fb467c067478051740a544dc82debe1c22285d2fb9a2b52ac0186f4 bytes=24355 lines=361 redactions=0
+@@ raw 2-361 sha256=873af4edcec13dac9a8c668429feda5741ba07ad23f4f2fc22dd847650b21faf
+=================================== FAILURES ===================================
+_______________ test_only_a_new_failure_that_repeats_is_noticed ________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:99: in test_only_a_new_failure_that_repeats_is_noticed
+    assert world.main() == 0
+           ^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
+    return run.main(
+.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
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
+run.py: error: unrecognized arguments: --prepare-command true
+____________ test_a_run_with_no_failure_line[clean0-patched0-False] ____________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:122: in test_a_run_with_no_failure_line
+    assert world.main() == 0
+           ^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
+    return run.main(
+.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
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
+run.py: error: unrecognized arguments: --prepare-command true
+____________ test_a_run_with_no_failure_line[clean1-patched1-True] _____________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:122: in test_a_run_with_no_failure_line
+    assert world.main() == 0
+           ^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
+    return run.main(
+.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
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
+run.py: error: unrecognized arguments: --prepare-command true
+__________ test_a_patch_that_does_not_apply_stops_before_any_command ___________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:132: in test_a_patch_that_does_not_apply_stops_before_any_command
+    assert world.main(test=f"touch {ran}", lint=f"touch {ran}") == 2
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
+    return run.main(
+.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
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
+run.py: error: unrecognized arguments: --prepare-command true
+________________ test_a_missing_patch_stops_before_any_command _________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:142: in test_a_missing_patch_stops_before_any_command
+    assert world.main(test=f"touch {ran}", lint=f"touch {ran}") == 2
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
+    return run.main(
+.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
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
+run.py: error: unrecognized arguments: --prepare-command true
+_______ test_a_command_past_its_time_is_not_noticed_and_leaves_no_child ________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:158: in test_a_command_past_its_time_is_not_noticed_and_leaves_no_child
+    assert world.main(lint=command) == 0
+           ^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
+    return run.main(
+.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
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
+run.py: error: unrecognized arguments: --prepare-command true
+_________ test_an_interrupted_run_leaves_no_child_no_clone_and_no_lock _________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:176: in test_an_interrupted_run_leaves_no_child_no_clone_and_no_lock
+    world.main(test=command)
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
+    return run.main(
+.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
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
+run.py: error: unrecognized arguments: --prepare-command true
+____________ test_the_baseline_holds_its_lock_while_a_command_runs _____________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:186: in test_the_baseline_holds_its_lock_while_a_command_runs
+    assert world.main(lint=f"test -e {world.runs}/locks/baseline.lock") == 0
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
+    return run.main(
+.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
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
+run.py: error: unrecognized arguments: --prepare-command true
+______________________ test_a_job_lock_stops_the_baseline ______________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:195: in test_a_job_lock_stops_the_baseline
+    assert world.main() == 2
+           ^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
+    return run.main(
+.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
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
+run.py: error: unrecognized arguments: --prepare-command true
+_____ test_every_clone_is_prepared_after_its_patch_and_before_its_commands _____
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:218: in test_every_clone_is_prepared_after_its_patch_and_before_its_commands
+    assert world.main(prepare=note, lint=lint) == 0
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
+    return run.main(
+.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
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
+run.py: error: unrecognized arguments: --prepare-command sh -c 'cat state.txt >> /tmp/pytest-of-coder/pytest-5257/test_every_clone_is_prepared_a0/seen; echo ready > prepared.txt'
+_________ test_a_preparation_that_fails_leaves_no_record_and_no_clone __________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:227: in test_a_preparation_that_fails_leaves_no_record_and_no_clone
+    assert world.main(prepare="false") == 2
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
+    return run.main(
+.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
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
+run.py: error: unrecognized arguments: --prepare-command false
+_____________ test_the_tests_left_out_replace_what_the_caller_had ______________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:236: in test_the_tests_left_out_replace_what_the_caller_had
+    assert world.main(lint=f"sh -c 'echo \"$PYTEST_ADDOPTS\" > {seen}'") == 0
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
+    return run.main(
+.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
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
+run.py: error: unrecognized arguments: --prepare-command true
+____ test_clean_only_runs_the_unpatched_clone_and_writes_nothing[state0-0] _____
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:248: in test_clean_only_runs_the_unpatched_clone_and_writes_nothing
+    assert world.main(more=["--clean-only"]) == code
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
+    return run.main(
+.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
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
+run.py: error: unrecognized arguments: --prepare-command true --clean-only
+____ test_clean_only_runs_the_unpatched_clone_and_writes_nothing[state1-1] _____
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:248: in test_clean_only_runs_the_unpatched_clone_and_writes_nothing
+    assert world.main(more=["--clean-only"]) == code
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
+    return run.main(
+.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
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
+run.py: error: unrecognized arguments: --prepare-command true --clean-only
+____ test_clean_only_runs_the_unpatched_clone_and_writes_nothing[state2-1] _____
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:248: in test_clean_only_runs_the_unpatched_clone_and_writes_nothing
+    assert world.main(more=["--clean-only"]) == code
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
+    return run.main(
+.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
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
+run.py: error: unrecognized arguments: --prepare-command true --clean-only
+______________ test_the_baseline_adds_one_record_per_fault[False] ______________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:162: in test_the_baseline_adds_one_record_per_fault
+    assert world.main() == 0
+           ^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
+    return run.main(
+.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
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
+run.py: error: unrecognized arguments: --prepare-command true
+______________ test_the_baseline_adds_one_record_per_fault[True] _______________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:162: in test_the_baseline_adds_one_record_per_fault
+    assert world.main() == 0
+           ^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:63: in main
+    return run.main(
+.dev/eval-workspaces/exp-autonomy-suite/run.py:623: in main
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
+run.py: error: unrecognized arguments: --prepare-command true
+_ test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones[make test-make sync-dev-False] _
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:186: in test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones
+    "prepare_command": prepare, "deselected": list(baseline.DESELECTED),
+                                                   ^^^^^^^^^^^^^^^^^^^
+E   AttributeError: module 'baseline' has no attribute 'DESELECTED'
+_ test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones[true-make sync-dev-True] _
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:186: in test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones
+    "prepare_command": prepare, "deselected": list(baseline.DESELECTED),
+                                                   ^^^^^^^^^^^^^^^^^^^
+E   AttributeError: module 'baseline' has no attribute 'DESELECTED'
+_ test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones[make test-true-True] _
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:186: in test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones
+    "prepare_command": prepare, "deselected": list(baseline.DESELECTED),
+                                                   ^^^^^^^^^^^^^^^^^^^
+E   AttributeError: module 'baseline' has no attribute 'DESELECTED'
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_only_a_new_failure_that_repeats_is_noticed
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_a_run_with_no_failure_line[clean0-patched0-False]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_a_run_with_no_failure_line[clean1-patched1-True]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_a_patch_that_does_not_apply_stops_before_any_command
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_a_missing_patch_stops_before_any_command
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_a_command_past_its_time_is_not_noticed_and_leaves_no_child
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_an_interrupted_run_leaves_no_child_no_clone_and_no_lock
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_the_baseline_holds_its_lock_while_a_command_runs
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_a_job_lock_stops_the_baseline
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_every_clone_is_prepared_after_its_patch_and_before_its_commands
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_a_preparation_that_fails_leaves_no_record_and_no_clone
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_the_tests_left_out_replace_what_the_caller_had
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_clean_only_runs_the_unpatched_clone_and_writes_nothing[state0-0]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_clean_only_runs_the_unpatched_clone_and_writes_nothing[state1-1]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_clean_only_runs_the_unpatched_clone_and_writes_nothing[state2-1]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_the_baseline_adds_one_record_per_fault[False]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_the_baseline_adds_one_record_per_fault[True]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones[make test-make sync-dev-False]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones[true-make sync-dev-True]
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_a_baseline_record_says_whether_its_commands_were_the_fixed_ones[make test-true-True]
+20 failed, 17 passed in 12.35s
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t1-test.md b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t1-test.md
new file mode 100644
index 0000000000..9db051aeee
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Freeze-20261227-195952/artifacts/t1-test.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=2 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t1-test-20261227T203049Z-0a0c2526.log sha256=0a0c25262954507170fac295969472760b46ba71a6561a30a9c7da4efafaf1d8 bytes=100 lines=2 redactions=0
+@@ raw 2-2 sha256=4e6b69f444162bf81d28a8779055c2937c97c66d2b182415ed76848d273f5dcc
+68 passed in 18.02s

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
