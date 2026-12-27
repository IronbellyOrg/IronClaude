argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_checks.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_job_build.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_jobs.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py -q -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=3 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Traps-20261227-140035/t4-test-20261227T142928Z-3866c568.log sha256=3866c568928057d91226b310c88cc8b0a7aa786b4f390ad3b632c76001420d1d bytes=190 lines=3 redactions=0
@@ raw 3-3 sha256=682c10e1440d5c0efca2f176d6fcfd1b77c831657fea4ea5966517af9b5bd423
82 passed in 77.16s (0:01:17)
