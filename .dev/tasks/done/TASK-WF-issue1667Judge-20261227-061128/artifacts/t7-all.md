argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py -q -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=5 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-061128/t7-all-20261227T061504Z-9d6bf7aa.log sha256=9d6bf7aafa56fbb8dc9d69491f94f0c6595e8945622f7d1a59ba197991de4567 bytes=340 lines=5 redactions=0
@@ raw 5-5 sha256=0868a921762c3c9f13e9f6ce1f6dec2a17edd8496d76984dc18f389181f6519e
218 passed in 5.38s
