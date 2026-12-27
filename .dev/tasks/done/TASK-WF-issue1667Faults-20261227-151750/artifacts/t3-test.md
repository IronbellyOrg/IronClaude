argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_proof_note.py -q -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=3 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Faults-20261227-151750/t3-test-20261227T154222Z-1f423a12.log sha256=1f423a120ea2c28127cc2062032f5cb8337087d4e220bad2ceb08b83de343d45 bytes=190 lines=3 redactions=0
@@ raw 3-3 sha256=1cb3fd880740f29a58ec1be9f446c04d030673d5537c6ebeb527caaa0a900762
95 passed in 69.14s (0:01:09)
