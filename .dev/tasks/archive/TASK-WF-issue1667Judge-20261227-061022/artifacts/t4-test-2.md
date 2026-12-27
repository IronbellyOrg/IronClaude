argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py -q -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=3 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-045454/t4-test-2-20261227T050920Z-81059637.log sha256=8105963736a605c877f6e7884b6163886bf17f99937428c22d471211b7b55c25 bytes=180 lines=3 redactions=0
@@ raw 3-3 sha256=c594d78a8042c3254d5b2832d0684da7d9163c286a6ffa5e5ec30b4470ce50c6
123 passed in 2.47s
