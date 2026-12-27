argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py -q -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=3 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-045454/t4-test-3-20261227T051235Z-61669bfd.log sha256=61669bfde96a7d726673a19531813f5d2b387bae188c8b5cd05ec1e0dc466b5d bytes=180 lines=3 redactions=0
@@ raw 3-3 sha256=61b81cd02a8e0734aeffa367a8d8e892f0b7d0967386fc3d5ba10c8578f301cc
133 passed in 2.50s
