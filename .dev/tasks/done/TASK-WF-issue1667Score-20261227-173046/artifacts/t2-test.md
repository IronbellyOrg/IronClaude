argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_baseline.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py -q -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=5 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Score-20261227-173046/t2-test-20261227T174559Z-fdc20310.log sha256=fdc2031017bd0e3d28c677d139644385a151ce58c65d1d3c33aa8846ac5d2b32 bytes=341 lines=5 redactions=0
@@ raw 5-5 sha256=23b8194466a7b0c7bfd947c9334f085db51def63e37c337e02f56aa6d9cd0127
288 passed in 39.13s
