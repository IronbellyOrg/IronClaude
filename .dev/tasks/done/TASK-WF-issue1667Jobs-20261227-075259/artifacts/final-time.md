argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py -q -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=2 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Jobs-20261227-075259/final-time-20261227T090408Z-1859106e.log sha256=1859106e74ca07cfda6037abf475114d02f958c284c6cb15958ce8fc7e1808ef bytes=100 lines=2 redactions=0
@@ raw 2-2 sha256=2d889246b8ada37cdaaf95a9bb9500d478880d6b128e63fb0c114ab38396d491
25 passed in 48.74s
