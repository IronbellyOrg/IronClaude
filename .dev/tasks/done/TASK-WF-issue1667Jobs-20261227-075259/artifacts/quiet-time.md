argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py -q -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=2 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Jobs-20261227-075259/quiet-time-20261227T091624Z-ae4c18af.log sha256=ae4c18af50c0983e96f04f27ed3524b7b0afc1f45bd092c925fd32447edd7089 bytes=100 lines=2 redactions=0
@@ raw 2-2 sha256=56d3f2afbb2e5e71675cc65028655de94fc0aded5eab6e6f129749e719f3f344
25 passed in 27.60s
