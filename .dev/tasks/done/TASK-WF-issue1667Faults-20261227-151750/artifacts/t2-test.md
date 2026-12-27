argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_faults.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_standin.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py -q -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=3 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Faults-20261227-151750/t2-test-20261227T153612Z-66c9455a.log sha256=66c9455aa2718b5bcbf3504b543892733601c471f317d5d37309f9ab5cccb3ab bytes=191 lines=3 redactions=0
@@ raw 3-3 sha256=08d84a7dded1e4d1ace4fa063673dd19de312d2bf3cb26aa7ccc06d5b6b901bb
126 passed in 67.23s (0:01:07)
