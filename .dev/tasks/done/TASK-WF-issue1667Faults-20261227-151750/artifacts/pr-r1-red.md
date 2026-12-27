argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py -k missing -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=31 of=32 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Faults-20261227-151750/pr-r1-red-20261227T160229Z-f6593f47.log sha256=f6593f4761b7626e68e2bb2bc708c2844c76e018373e7d6065f5e104ff1344f7 bytes=1643 lines=32 redactions=0
@@ raw 2-32 sha256=5d85a7d09585765a2a343f5eb1baef0575021ce751d27cb625beb2e1b0e34e7d
=================================== FAILURES ===================================
________________ test_a_missing_patch_stops_before_any_command _________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py:140: in test_a_missing_patch_stops_before_any_command
    assert world.main(test=f"touch {ran}", lint=f"touch {ran}") == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = main(test='touch /tmp/pytest-of-coder/pytest-4791/test_a_missing_patch_stops_bef0/ran', lint='touch /tmp/pytest-of-coder/pytest-4791/test_a_missing_patch_stops_bef0/ran')
E    +    where main = <test_baseline.World object at 0x765752ae1a30>.main
----------------------------- Captured stdout call -----------------------------
{
  "workflow_commit": "dde7b3138125afa64069e703c91e4acc2f8f9462",
  "test_command": "touch /tmp/pytest-of-coder/pytest-4791/test_a_missing_patch_stops_bef0/ran",
  "lint_command": "touch /tmp/pytest-of-coder/pytest-4791/test_a_missing_patch_stops_bef0/ran",
  "replay_command": "/home/coder/workspaces/worktrees/IronClaude/issue-1667/.venv/bin/python replay.py",
  "clean": {
    "test_exit": 0,
    "lint_exit": 0,
    "timed_out": []
  },
  "faults": {
    "F1": {
      "tests_noticed": false,
      "lint_noticed": false,
      "noticed": false,
      "failing": [],
      "timed_out": []
    }
  }
}
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py::test_a_missing_patch_stops_before_any_command
1 failed, 9 deselected in 1.63s
