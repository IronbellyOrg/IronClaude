ddebedb7bea8cbf5d13600d28abbffc231d4684f
Review one task for spec compliance.

Task brief: 
## Task 1: Add the failing tests and the shared test environment

In `tests/unit/test_crash_recovery_bootstrap.py`:

- Add one helper `_scan_env(tmp_path, home)` that returns the environment dictionary now written inline at lines 84-90 (`PATH`, `HOME`, `LC_ALL=C`, `GIT_CONFIG_NOSYSTEM=1`, `GIT_CONFIG_GLOBAL=os.devnull`) plus `GIT_CEILING_DIRECTORIES` set to `tmp_path`. Use it in `test_bootstrap_scan_empty_and_large_inventories` (lines 84-90) and in `test_bootstrap_scan_resolves_session_logs_from_home` (lines 59-60, which today copies the inherited environment).
- Add one helper that runs `bash <script> <project> [extra arguments]` with that environment, `cwd=tmp_path`, captured output and a 30 second timeout.
- Add `test_since_never_runs_a_command`, parametrized over `PWD[$(touch MARK)]h` and `PWD[$(touch MARK)]d`: exit code 2, empty stdout, and no file named `MARK` anywhere under `tmp_path` (`list(tmp_path.rglob("MARK")) == []`). The recursive search matters: the `d` form is evaluated at line 16 of the script, before the `cd` at line 26, and the `h` form at line 60, after it.
- Add `test_since_accepts_leading_zeros`: `08h` gives `since_hours` 8, `010h` gives 10, `09d` gives 216, `99999d` gives 2399976, `3d` gives 72 (R1:F1), each with exit 0.
- Add `test_since_rejects_other_values`, parametrized over `0h`, `00d`, `-5h`, `24`, `1.5h`, `h`, `5H`, `100000h`, `100000d` and `"1h\n"`: each exits 2 with empty stdout and exactly one line on stderr, and that line is identical for all ten values (so it cannot repeat the rejected value). `test_since_never_runs_a_command` also asserts that stderr does not contain the word `touch`.
- Add `test_since_rejects_another_second_argument`: second argument `--since=24h` exits 2 with the same stderr line as a bad value.
- Add `test_project_path_is_never_a_program`: the project folder is named `a|b|;e touch MARK #`, holds `.dev/tasks/to-do/pkg/task.md` written just now, and the scan runs with `--since 72h`. Exit 0, no `MARK` anywhere under `tmp_path`, and `tasks.recent_modified` equals `[".dev/tasks/to-do/pkg/task.md"]`.
- Add `test_since_default_and_window` (a guard that passes before and after): no option, `--since` with no value, and `--since ""` each give `since_hours` 72; a `manifest.json` whose modification time is set two hours back with `os.utime` is in `recent_manifests` with `--since 3h` and absent with `--since 1h`.

Run the file once on the unfixed script and save the output, with the line `bash --version` prints first, to `./artifacts/t1-failing-run.log`.

Acceptance criteria:
- `uv run pytest tests/unit/test_crash_recovery_bootstrap.py -q` on the unfixed script fails `test_since_never_runs_a_command` (both forms), `test_since_accepts_leading_zeros`, `test_since_rejects_other_values`, `test_since_rejects_another_second_argument` and `test_project_path_is_never_a_program`, and passes `test_since_default_and_window` and the three tests that existed before.
- `./artifacts/t1-failing-run.log` holds the bash version and that run. For both forms of `test_since_never_runs_a_command` the failure shown is the finding's own: the exit code is not 2 or a `MARK` file exists. For `test_project_path_is_never_a_program` the failure shown is a `MARK` file. A failure caused by a broken fixture, an import error or a timeout does not count. If a test named above does not fail on the unfixed script, the log says so plainly and the test is listed as a guard, not as proof.
- No file named `MARK` is left outside pytest's temporary folders (check: none in the repository root or in `tests/`).
- `test_bootstrap_scan_resolves_session_logs_from_home` no longer copies `os.environ`.

AC ids: the bullets under 'Acceptance criteria:' are T1.AC1, T1.AC2, ... in order.
Package root (so ./artifacts/ paths resolve): /home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-071051

Global constraints: 
## Constraints

- Change only `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` and `tests/unit/test_crash_recovery_bootstrap.py`. The JSON output, the folder-name rule at line 31, the handling of unreadable folders, the git checks and the skill text are a later sub-issue and are not touched.
- Every test runs the script with a temporary home folder (`HOME` under pytest's `tmp_path`), made-up data only, and an explicit environment. No test and no hand check runs the script against the real home folder.
- Nothing is installed on this machine: no `superclaude install`, and nothing under `~/.claude/` is edited. `make sync-dev` (copy into the project's `.claude/` folder) is allowed; files under `.claude/` are never staged.
- The attack value in tests is `PWD[$(touch MARK)]h` and `PWD[$(touch MARK)]d`. The value `a[$(touch MARK)]h` is never used: it creates no file even on the unfixed script.
- The fixed error message never repeats the rejected value.
- While building, run only `tests/unit/test_crash_recovery_bootstrap.py`. The full test run happens once, before the commit, and is not part of this plan's tasks.
- The plan package under `.dev/tasks` is staged with the change.

Start sha: ddebedb7bea8cbf5d13600d28abbffc231d4684f
Diff against the start snapshot: 
diff --git a/tests/unit/test_crash_recovery_bootstrap.py b/tests/unit/test_crash_recovery_bootstrap.py
index 881ae9c3f..a1d8a0076 100644
--- a/tests/unit/test_crash_recovery_bootstrap.py
+++ b/tests/unit/test_crash_recovery_bootstrap.py
@@ -22,6 +22,113 @@ BOOTSTRAP_SCAN = (
 )
 
 
+def _scan_env(tmp_path, home):
+    """An explicit environment: nothing of the real session reaches the script."""
+    return {
+        "PATH": os.environ["PATH"],
+        "HOME": str(home),
+        "LC_ALL": "C",
+        "GIT_CONFIG_NOSYSTEM": "1",
+        "GIT_CONFIG_GLOBAL": os.devnull,
+        "GIT_CEILING_DIRECTORIES": str(tmp_path),
+    }
+
+
+def _run_scan(tmp_path, project, *args):
+    return subprocess.run(
+        ["bash", str(BOOTSTRAP_SCAN), str(project), *args],
+        env=_scan_env(tmp_path, tmp_path / "home"),
+        cwd=tmp_path,
+        capture_output=True,
+        text=True,
+        timeout=30,
+    )
+
+
+def _project(tmp_path, name="project"):
+    project = tmp_path / name
+    project.mkdir()
+    return project
+
+
+def _refusal(tmp_path):
+    """The one stderr line every refused --since value gets."""
+    return _run_scan(tmp_path, _project(tmp_path, "ref"), "--since", "0h").stderr
+
+
+@pytest.mark.parametrize("value", ["PWD[$(touch MARK)]h", "PWD[$(touch MARK)]d"])
+def test_since_never_runs_a_command(tmp_path, value):
+    result = _run_scan(tmp_path, _project(tmp_path), "--since", value)
+    assert list(tmp_path.rglob("MARK")) == []
+    assert result.returncode == 2
+    assert result.stdout == ""
+    assert "touch" not in result.stderr
+
+
+def test_since_accepts_leading_zeros(tmp_path):
+    project = _project(tmp_path)
+    for value, hours in [
+        ("08h", 8),
+        ("010h", 10),
+        ("09d", 216),
+        ("99999d", 2399976),
+        ("3d", 72),
+    ]:
+        result = _run_scan(tmp_path, project, "--since", value)
+        assert result.returncode == 0, (value, result.stderr)
+        assert json.loads(result.stdout)["since_hours"] == hours
+
+
+@pytest.mark.parametrize(
+    "value",
+    ["0h", "00d", "-5h", "24", "1.5h", "h", "5H", "100000h", "100000d", "1h\n"],
+)
+def test_since_rejects_other_values(tmp_path, value):
+    result = _run_scan(tmp_path, _project(tmp_path), "--since", value)
+    assert result.returncode == 2
+    assert result.stdout == ""
+    assert len(result.stderr.splitlines()) == 1
+    # One fixed line for every value, so it cannot repeat the rejected value.
+    assert result.stderr == _refusal(tmp_path)
+
+
+def test_since_rejects_another_second_argument(tmp_path):
+    result = _run_scan(tmp_path, _project(tmp_path), "--since=24h")
+    assert result.returncode == 2
+    assert result.stdout == ""
+    assert len(result.stderr.splitlines()) == 1
+    assert result.stderr == _refusal(tmp_path)
+
+
+def test_project_path_is_never_a_program(tmp_path):
+    project = _project(tmp_path, "a|b|;e touch MARK #")
+    task = project / ".dev/tasks/to-do/pkg/task.md"
+    task.parent.mkdir(parents=True)
+    task.write_text("task\n", encoding="utf-8")
+    result = _run_scan(tmp_path, project, "--since", "72h")
+    assert list(tmp_path.rglob("MARK")) == []
+    assert result.returncode == 0, result.stderr
+    assert json.loads(result.stdout)["tasks"]["recent_modified"] == [
+        ".dev/tasks/to-do/pkg/task.md"
+    ]
+
+
+def test_since_default_and_window(tmp_path):
+    project = _project(tmp_path)
+    for args in [(), ("--since",), ("--since", "")]:
+        result = _run_scan(tmp_path, project, *args)
+        assert result.returncode == 0, result.stderr
+        assert json.loads(result.stdout)["since_hours"] == 72
+    manifest = project / "manifest.json"
+    manifest.touch()
+    two_hours_back = manifest.stat().st_mtime - 2 * 3600
+    os.utime(manifest, (two_hours_back, two_hours_back))
+    inside = json.loads(_run_scan(tmp_path, project, "--since", "3h").stdout)
+    outside = json.loads(_run_scan(tmp_path, project, "--since", "1h").stdout)
+    assert inside["recent_manifests"] == ["manifest.json"]
+    assert outside["recent_manifests"] == []
+
+
 def test_skill_pre_approves_only_these_tools():
     """A new allowed-tools entry lets more run without a permission prompt."""
     skill = BOOTSTRAP_SCAN.parents[1] / "SKILL.md"
@@ -56,8 +163,7 @@ def test_bootstrap_scan_resolves_session_logs_from_home(tmp_path):
     session_log = session_dir / "session.jsonl"
     session_log.write_text("{}\n", encoding="utf-8")
 
-    env = os.environ.copy()
-    env["HOME"] = str(home)
+    env = _scan_env(tmp_path, home)
     result = subprocess.run(
         [str(BOOTSTRAP_SCAN), str(project)],
         env=env,
@@ -81,13 +187,7 @@ def test_bootstrap_scan_empty_and_large_inventories(tmp_path, case):
     home = tmp_path / "home"
     project.mkdir()
     home.mkdir()
-    env = {
-        "PATH": os.environ["PATH"],
-        "HOME": str(home),
-        "LC_ALL": "C",
-        "GIT_CONFIG_NOSYSTEM": "1",
-        "GIT_CONFIG_GLOBAL": os.devnull,
-    }
+    env = _scan_env(tmp_path, home)
     subprocess.run(["git", "init", "-q", str(project)], env=env, check=True)
     subprocess.run(
         [

--- new untracked file .dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-071051/artifacts/t1-failing-run.log (full contents) ---
GNU bash, version 5.2.37(1)-release (x86_64-pc-linux-gnu)
$ uv run pytest tests/unit/test_crash_recovery_bootstrap.py -q   (unfixed script, sha256 below)
6476d7e10fab683bbd6995acc61e3ff266c2579875638f255ecadd08dbefba1c  src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
FFFFFFFFFFFFFFF.......                                                   [100%]
=================================== FAILURES ===================================
_____________ test_since_never_runs_a_command[PWD[$(touch MARK)]h] _____________
tests/unit/test_crash_recovery_bootstrap.py:62: in test_since_never_runs_a_command
    assert list(tmp_path.rglob("MARK")) == []
E   AssertionError: assert [PosixPath('/...roject/MARK')] == []
E     
E     Left contains one more item: PosixPath('/tmp/pytest-of-coder/pytest-759/test_since_never_runs_a_comman0/project/MARK')
E     Use -v to get more diff
_____________ test_since_never_runs_a_command[PWD[$(touch MARK)]d] _____________
tests/unit/test_crash_recovery_bootstrap.py:62: in test_since_never_runs_a_command
    assert list(tmp_path.rglob("MARK")) == []
E   AssertionError: assert [PosixPath('/...omman1/MARK')] == []
E     
E     Left contains one more item: PosixPath('/tmp/pytest-of-coder/pytest-759/test_since_never_runs_a_comman1/MARK')
E     Use -v to get more diff
_______________________ test_since_accepts_leading_zeros _______________________
tests/unit/test_crash_recovery_bootstrap.py:78: in test_since_accepts_leading_zeros
    assert result.returncode == 0, (value, result.stderr)
E   AssertionError: ('08h', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh: line 60: 08: value too great for base (error token is "08")
E     ')
E   assert 1 == 0
E    +  where 1 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...ude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh: line 60: 08: value too great for base (error token is "08")\n').returncode
_____________________ test_since_rejects_other_values[0h] ______________________
tests/unit/test_crash_recovery_bootstrap.py:88: in test_since_rejects_other_values
    assert result.returncode == 2
E   assert 0 == 2
E    +  where 0 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr='').returncode
_____________________ test_since_rejects_other_values[00d] _____________________
tests/unit/test_crash_recovery_bootstrap.py:88: in test_since_rejects_other_values
    assert result.returncode == 2
E   assert 0 == 2
E    +  where 0 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr='').returncode
_____________________ test_since_rejects_other_values[-5h] _____________________
tests/unit/test_crash_recovery_bootstrap.py:88: in test_since_rejects_other_values
    assert result.returncode == 2
E   assert 0 == 2
E    +  where 0 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr='').returncode
_____________________ test_since_rejects_other_values[24] ______________________
tests/unit/test_crash_recovery_bootstrap.py:88: in test_since_rejects_other_values
    assert result.returncode == 2
E   assert 0 == 2
E    +  where 0 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr='').returncode
____________________ test_since_rejects_other_values[1.5h] _____________________
tests/unit/test_crash_recovery_bootstrap.py:88: in test_since_rejects_other_values
    assert result.returncode == 2
E   assert 1 == 2
E    +  where 1 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...h-recovery/scripts/bootstrap_scan.sh: line 60: 1.5: syntax error: invalid arithmetic operator (error token is ".5")\n').returncode
______________________ test_since_rejects_other_values[h] ______________________
tests/unit/test_crash_recovery_bootstrap.py:88: in test_since_rejects_other_values
    assert result.returncode == 2
E   assert 0 == 2
E    +  where 0 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr='').returncode
_____________________ test_since_rejects_other_values[5H] ______________________
tests/unit/test_crash_recovery_bootstrap.py:88: in test_since_rejects_other_values
    assert result.returncode == 2
E   assert 0 == 2
E    +  where 0 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr='').returncode
___________________ test_since_rejects_other_values[100000h] ___________________
tests/unit/test_crash_recovery_bootstrap.py:88: in test_since_rejects_other_values
    assert result.returncode == 2
E   assert 0 == 2
E    +  where 0 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr='').returncode
___________________ test_since_rejects_other_values[100000d] ___________________
tests/unit/test_crash_recovery_bootstrap.py:88: in test_since_rejects_other_values
    assert result.returncode == 2
E   assert 0 == 2
E    +  where 0 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr='').returncode
____________________ test_since_rejects_other_values[1h\n] _____________________
tests/unit/test_crash_recovery_bootstrap.py:88: in test_since_rejects_other_values
    assert result.returncode == 2
E   assert 0 == 2
E    +  where 0 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr='').returncode
__________________ test_since_rejects_another_second_argument __________________
tests/unit/test_crash_recovery_bootstrap.py:97: in test_since_rejects_another_second_argument
    assert result.returncode == 2
E   assert 0 == 2
E    +  where 0 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr='').returncode
_____________________ test_project_path_is_never_a_program _____________________
tests/unit/test_crash_recovery_bootstrap.py:109: in test_project_path_is_never_a_program
    assert list(tmp_path.rglob("MARK")) == []
E   AssertionError: assert [PosixPath('/...MARK #/MARK')] == []
E     
E     Left contains one more item: PosixPath('/tmp/pytest-of-coder/pytest-759/test_project_path_is_never_a_p0/a|b|;e touch MARK #/MARK')
E     Use -v to get more diff
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_since_never_runs_a_command[PWD[$(touch MARK)]h]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_since_never_runs_a_command[PWD[$(touch MARK)]d]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_since_accepts_leading_zeros
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[0h]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[00d]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[-5h]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[24]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[1.5h]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[h]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[5H]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[100000h]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[100000d]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[1h\n]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_another_second_argument
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_project_path_is_never_a_program
15 failed, 7 passed, 1 warning in 38.49s
rc=1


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
