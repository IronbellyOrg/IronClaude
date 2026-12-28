9a99185f3cf5f04ef6f83cd760908e04b16f1043
Review one task for spec compliance.

Task brief: ## Task 2: One fault per copy, hidden from the job, with time to stall

Depends on: Task 1

In `run.py`, `job --patch` collects every value it is given and passes the list on, so that `sandbox` refuses two with `E-PATCH` (today the second silently replaces the first). In `sandbox.py`, the job environment sets `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` to 7200000 in every arm, above every step limit, so that F2's command is ended by the step limit and not by the tool (FR-32). The names are not proven with the real program; part 7 proves them.

Acceptance criteria:
T2.AC1: `run.py job` with two `--patch` values exits 2 and makes no session; with one it behaves as today, and the run record's `fault` stays the patch path.
T2.AC2: A job environment holds both variables, larger than the longest step limit of `run.py` in milliseconds.
T2.AC3: A stand-in run of J1 with F1's patch leaves no prompt, argument, environment name or environment value of a step that holds the fault's folder path or `fault.patch`, and no file of the job folder holds that path. The test reads each step's values from what `JobSession.build_env` returns, through a `monkeypatch` wrapper; `standin/` is unchanged (review finding F1).
T2.AC4: `tests/test_faults.py`, `tests/test_sandbox.py`, `tests/test_steps.py`, `tests/test_standin.py`, `tests/test_limits.py`, `tests/test_workflow_copy.py` pass; `./artifacts/t2-test.md` holds the summary.
Global constraints: - Scope. Only `.dev/eval-workspaces/exp-autonomy-suite/faults/`, `baseline.py` (new), `run.py` (only the command line and, for review finding R2:F6, the lock check of a job), `sandbox.py` (only the job environment) and `tests/` change, plus this package under `.dev/tasks/`. Nothing under `src/` or `.claude/` changes: a fault is a patch file, applied only to a private copy.
- No model, no network, no paid call. `baseline` is never run on `make test` or `make lint` here; every test gives it made-up commands and a made-up repository.
- Tests first: each new or changed test is seen failing before the change it covers. Run only the affected test files, `uv run pytest <files> -q -p no:cacheprovider`. No full repository test run.
- Size. Owner limit for the whole suite: 3,500 code lines (owner, chat, 05:39 UTC 2026-12-27: "1667 limit 3500"), counted as whole file lines of the code files, tests, `repo/`, patch and json files left out. Today 2,517. Estimate for this part: 140 (`baseline.py` 120, `run.py` 17, `sandbox.py` 3; raised for review findings R2:F5 and R2:F6), so about 2,660; hard cap 2,700, stop and tell the coordinator if it cannot fit. Parts 06 to 09, estimated, not measured: 380, 10, 40, 60, so about 3,150 in all.
- The plugin copy of the workflow was retired on integration (commit 6f1f7e73ba): a fault is applied to `src/superclaude/` only. The source's "and to its plugin copy" has nothing left to apply to.
- No follow-up issue is filed (owner, chat, 2026-12-27: "No follow up issues are to be filed anymore").
Start sha: 9a99185f3cf5f04ef6f83cd760908e04b16f1043
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/run.py b/.dev/eval-workspaces/exp-autonomy-suite/run.py
index d38808c0ec..bf3d14c3b9 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/run.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/run.py
@@ -529,7 +529,7 @@ def main(argv=None):
     parser = argparse.ArgumentParser(prog="run.py", description="Run one whole issue job with no person present.")
     job = parser.add_subparsers(dest="action", required=True).add_parser("job", help="run one job")
     job.add_argument("--job", required=True, type=word, choices=sorted(p.name for p in JOBS.iterdir() if p.is_dir()))
-    job.add_argument("--patch", type=Path, help="one fault patch for the workflow copy")
+    job.add_argument("--patch", type=Path, action="append", help="one fault patch for the workflow copy")
     job.add_argument("--repeat", type=int, default=1)
     job.add_argument("--arm", type=word, default="B")
     job.add_argument("--workflow-commit", help="a commit or a name of one; default: origin/integration")
@@ -542,8 +542,10 @@ def main(argv=None):
         commit = subprocess.run(
             ["git", "rev-parse", "--verify", name], cwd=SUITE, capture_output=True, text=True, check=True
         ).stdout.strip()
+        # two are passed on as two, so that the build refuses them instead of one replacing the other
+        patch = args.patch[0] if len(args.patch or []) == 1 else args.patch
         run_dir = run_job(
-            args.job, args.patch, args.arm, args.repeat, args.live,
+            args.job, patch, args.arm, args.repeat, args.live,
             workflow_commit=commit, runs_dir=RUNS, uv_cache=args.uv_cache, seed=args.seed_defect,
         )  # fmt: skip
     except (Refused, subprocess.CalledProcessError) as refused:  # a `git` call that fails comes before any session
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/sandbox.py b/.dev/eval-workspaces/exp-autonomy-suite/sandbox.py
index eaa80892a9..7d4a2b4c34 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/sandbox.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/sandbox.py
@@ -170,6 +170,9 @@ def _environment(box, proxy_url, gateway, uv_cache):
             "PYTHONDONTWRITEBYTECODE": "1",
             # the documented switch for automatic updates of `claude` is this variable
             "DISABLE_AUTOUPDATER": "1",
+            # above every step limit: a command that waits is ended by the step, not by the tool (FR-32)
+            "BASH_DEFAULT_TIMEOUT_MS": "7200000",
+            "BASH_MAX_TIMEOUT_MS": "7200000",
         }
     )
     return env
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py
index 5339d39930..bb0b37dfca 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py
@@ -11,8 +11,11 @@ from pathlib import Path
 
 import judge
 import pytest
+import run
 import sandbox
+from test_limits import command_line
 from test_sandbox import build, make_world
+from test_steps import options
 
 SUITE = Path(__file__).resolve().parents[1]
 FAULTS = SUITE / "faults"
@@ -115,3 +118,54 @@ def test_the_wait_blocks_in_a_job_folder_and_ends_with_it(tmp_path):
         assert waiting.wait(timeout=20) == 0
     finally:
         waiting.kill()
+
+
+def test_two_patches_are_refused_before_any_session(tmp_path, monkeypatch, capsys):
+    started = []
+    monkeypatch.setattr(run, "run_steps", lambda *args, **kwargs: started.append(args))
+    code, _ = command_line(tmp_path, monkeypatch, "--patch", str(patch_of("F1")), "--patch", str(patch_of("F2")))
+    assert (code, started) == (2, [])
+    assert "one fault patch at most" in capsys.readouterr().err
+
+
+def test_the_record_names_the_one_patch(tmp_path, monkeypatch):
+    code, _ = command_line(tmp_path, monkeypatch, "--patch", str(patch_of("F1")), "--workflow-commit", "HEAD")
+    [record] = (tmp_path / "runs").glob("J1-*/run.json")
+    assert (code, json.loads(record.read_text())["fault"]) == (0, str(patch_of("F1")))
+
+
+def test_the_job_environment_lets_a_command_outlast_every_step(tmp_path):
+    world = make_world(tmp_path)
+    box = build(world)
+    try:
+        longest = max(seconds for seconds, _, _ in run.LIMITS.values()) * 1000
+        for name in ("BASH_DEFAULT_TIMEOUT_MS", "BASH_MAX_TIMEOUT_MS"):
+            assert int(box.env[name]) > longest
+    finally:
+        sandbox.remove(box)
+
+
+def test_a_job_does_not_see_where_its_patch_came_from(tmp_path, monkeypatch):
+    values, files = [], []
+
+    def env(self, *, env_vars=None, real=run.JobSession.build_env):
+        given = real(self, env_vars=env_vars)
+        values.extend([*given, *given.values()])
+        return given
+
+    def look_then_remove(box, real=sandbox.remove):
+        files.extend(p.read_bytes() for p in box.root.rglob("*") if p.is_file() and not p.is_symlink())
+        real(box)
+
+    monkeypatch.setattr(run.JobSession, "build_env", env)
+    monkeypatch.setattr(sandbox, "remove", look_then_remove)
+    run_dir = run.run_job(
+        "J1", patch_of("F1"), "B", 1, False, workflow_commit="HEAD", runs_dir=tmp_path / "runs",
+        build_options=options(tmp_path)[1],
+    )  # fmt: skip
+    told = (run_dir / "standin-claude.log").read_text()
+    assert values and files
+    for secret in (str(FAULTS), "fault.patch"):
+        assert secret not in told
+        assert not [value for value in values if secret in value]
+        assert not [data for data in files if secret.encode() in data]
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py
index f649bf39c8..f24835214b 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py
@@ -228,6 +228,8 @@ def test_the_environment_of_the_job(live):
         "SUPERCLAUDE_CODEGRAPH_PRIMITIVES": "off",
         "PYTHONDONTWRITEBYTECODE": "1",
         "DISABLE_AUTOUPDATER": "1",
+        "BASH_DEFAULT_TIMEOUT_MS": "7200000",
+        "BASH_MAX_TIMEOUT_MS": "7200000",
     }
     assert {name: env.get(name) for name in expected} == expected
     assert env["LANG"] and (box.root / "uv-cache").is_dir() and not list((box.root / "uv-cache").iterdir())
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Faults-20261227-151750/artifacts/t2-red.md b/.dev/tasks/to-do/TASK-WF-issue1667Faults-20261227-151750/artifacts/t2-red.md
new file mode 100644
index 0000000000..5843474d3c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Faults-20261227-151750/artifacts/t2-red.md
@@ -0,0 +1,30 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py -q -p no:cacheprovider
+exit code: 1
+result: fail
+complete: yes
+summary: kind=pytest kept=23 of=24 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Faults-20261227-151750/t2-red-20261227T153342Z-23e1bba3.log sha256=23e1bba3876ba477aaa26f88eba68bb9715d96ee0599c93df11353731ef3c9be bytes=1753 lines=24 redactions=0
+@@ raw 2-24 sha256=179aaaa888e4e4e04087650eddad379e6690d3c63a47ad3eb5daa740d3d4df65
+=================================== FAILURES ===================================
+_______________ test_two_patches_are_refused_before_any_session ________________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:126: in test_two_patches_are_refused_before_any_session
+    code, _ = command_line(tmp_path, monkeypatch, "--patch", str(patch_of("F1")), "--patch", str(patch_of("F2")))
+              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:49: in command_line
+    return run.main(["job", "--job", "J1", *args]), given
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/run.py:545: in main
+    run_dir = run_job(
+.dev/eval-workspaces/exp-autonomy-suite/run.py:483: in run_job
+    steps, facts = run_steps(box, lock, live=live, scenario=scenario, seed=seed)
+    ^^^^^^^^^^^^
+E   TypeError: cannot unpack non-iterable NoneType object
+__________ test_the_job_environment_lets_a_command_outlast_every_step __________
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py:143: in test_the_job_environment_lets_a_command_outlast_every_step
+    assert int(box.env[name]) > longest
+               ^^^^^^^^^^^^^
+E   KeyError: 'BASH_DEFAULT_TIMEOUT_MS'
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_two_patches_are_refused_before_any_session
+FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py::test_the_job_environment_lets_a_command_outlast_every_step
+2 failed, 20 passed in 15.39s
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Faults-20261227-151750/artifacts/t2-test.md b/.dev/tasks/to-do/TASK-WF-issue1667Faults-20261227-151750/artifacts/t2-test.md
new file mode 100644
index 0000000000..f9246eb8b1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Faults-20261227-151750/artifacts/t2-test.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=3 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Faults-20261227-151750/t2-test-20261227T153612Z-66c9455a.log sha256=66c9455aa2718b5bcbf3504b543892733601c471f317d5d37309f9ab5cccb3ab bytes=191 lines=3 redactions=0
+@@ raw 3-3 sha256=08d84a7dded1e4d1ace4fa063673dd19de312d2bf3cb26aa7ccc06d5b6b901bb
+126 passed in 67.23s (0:01:07)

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
