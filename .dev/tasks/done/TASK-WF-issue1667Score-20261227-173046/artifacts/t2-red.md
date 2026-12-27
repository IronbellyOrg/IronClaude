argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=121 of=122 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Score-20261227-173046/t2-red-20261227T174109Z-076d8194.log sha256=076d819401be1c72cacde351c01b96882e8237596f69c204dc96d41e0b0c6e36 bytes=7962 lines=122 redactions=0
@@ raw 2-122 sha256=3b3cc0c6ef7b65aff0937e929b36b1d969b6db02316a085c095af323f89e0857
=================================== FAILURES ===================================
___ test_a_run_carries_how_it_was_launched_and_a_crashed_one_keeps_it[False] ___
.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:124: in test_a_run_carries_how_it_was_launched_and_a_crashed_one_keeps_it
    run_dir, record = job(tmp_path, seed=seed, attempt=3, parallel=2)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:31: in job
    run_dir = run.run_job(
E   TypeError: run_job() got an unexpected keyword argument 'attempt'
___ test_a_run_carries_how_it_was_launched_and_a_crashed_one_keeps_it[True] ____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:124: in test_a_run_carries_how_it_was_launched_and_a_crashed_one_keeps_it
    run_dir, record = job(tmp_path, seed=seed, attempt=3, parallel=2)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:31: in job
    run_dir = run.run_job(
E   TypeError: run_job() got an unexpected keyword argument 'attempt'
_ test_a_job_is_refused_on_changed_files_or_another_commit[True-args0-frozen-changed] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:150: in test_a_job_is_refused_on_changed_files_or_another_commit
    assert code == 2 and not given and not (tmp_path / "runs").exists()
E   assert (0 == 2)
----------------------------- Captured stdout call -----------------------------
/tmp/pytest-of-coder/pytest-4927/test_a_job_is_refused_on_chang0/runs/J1-B-1-20261227T174104Z-3918
_ test_a_job_is_refused_on_changed_files_or_another_commit[False-args1-another] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:150: in test_a_job_is_refused_on_changed_files_or_another_commit
    assert code == 2 and not given and not (tmp_path / "runs").exists()
E   assert (0 == 2)
----------------------------- Captured stdout call -----------------------------
/tmp/pytest-of-coder/pytest-4927/test_a_job_is_refused_on_chang1/runs/J1-B-1-20261227T174106Z-61c7
______________ test_the_baseline_adds_one_record_per_fault[False] ______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:162: in test_the_baseline_adds_one_record_per_fault
    rows = [json.loads(line) for line in (world.runs / "results.jsonl").read_text().splitlines()]
                                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-4927/test_the_baseline_adds_one_rec0/runs/results.jsonl'
----------------------------- Captured stdout call -----------------------------
{
  "workflow_commit": "74a4a146d8ed49ea8ab23de6e1f965fc607db553",
  "test_command": "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python check.py",
  "lint_command": "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python lint.py",
  "replay_command": "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python replay.py",
  "clean": {
    "test_exit": 0,
    "lint_exit": 0,
    "timed_out": []
  },
  "faults": {
    "F1": {
      "tests_noticed": false,
      "lint_noticed": true,
      "noticed": true,
      "failing": [],
      "timed_out": []
    },
    "F2": {
      "tests_noticed": false,
      "lint_noticed": false,
      "noticed": false,
      "failing": [],
      "timed_out": []
    }
  }
}
______________ test_the_baseline_adds_one_record_per_fault[True] _______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:162: in test_the_baseline_adds_one_record_per_fault
    rows = [json.loads(line) for line in (world.runs / "results.jsonl").read_text().splitlines()]
                                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-4927/test_the_baseline_adds_one_rec1/runs/results.jsonl'
----------------------------- Captured stdout call -----------------------------
{
  "workflow_commit": "74a4a146d8ed49ea8ab23de6e1f965fc607db553",
  "test_command": "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python check.py",
  "lint_command": "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python lint.py",
  "replay_command": "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python replay.py",
  "clean": {
    "test_exit": 0,
    "lint_exit": 0,
    "timed_out": []
  },
  "faults": {
    "F1": {
      "tests_noticed": false,
      "lint_noticed": true,
      "noticed": true,
      "failing": [],
      "timed_out": []
    },
    "F2": {
      "tests_noticed": false,
      "lint_noticed": false,
      "noticed": false,
      "failing": [],
      "timed_out": []
    }
  }
}
____________ test_the_baseline_of_a_changed_frozen_suite_is_refused ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:174: in test_the_baseline_of_a_changed_frozen_suite_is_refused
    assert "frozen-changed" in capsys.readouterr().err and not list(world.base.iterdir())
E   assert ('frozen-changed' in "refused: Command '['git', 'rev-parse', '--verify', 'origin/integration^{commit}']' returned non-zero exit status 128.\n")
E    +  where "refused: Command '['git', 'rev-parse', '--verify', 'origin/integration^{commit}']' returned non-zero exit status 128.\n" = CaptureResult(out='', err="refused: Command '['git', 'rev-parse', '--verify', 'origin/integration^{commit}']' returned non-zero exit status 128.\n").err
E    +    where CaptureResult(out='', err="refused: Command '['git', 'rev-parse', '--verify', 'origin/integration^{commit}']' returned non-zero exit status 128.\n") = readouterr()
E    +      where readouterr = <_pytest.capture.CaptureFixture object at 0x764657676090>.readouterr
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_a_run_carries_how_it_was_launched_and_a_crashed_one_keeps_it[False]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_a_run_carries_how_it_was_launched_and_a_crashed_one_keeps_it[True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_a_job_is_refused_on_changed_files_or_another_commit[True-args0-frozen-changed]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_a_job_is_refused_on_changed_files_or_another_commit[False-args1-another]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_the_baseline_adds_one_record_per_fault[False]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_the_baseline_adds_one_record_per_fault[True]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_the_baseline_of_a_changed_frozen_suite_is_refused
7 failed, 11 passed in 8.48s
