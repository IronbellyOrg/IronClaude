argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_outcome.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py -q -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=5 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-055536/t7-all-20261227T060636Z-9c034744.log sha256=9c034744805b8922883da983e9df4c62e6ac3498a152df9c1906bacbd45c18ed bytes=340 lines=5 redactions=0
@@ raw 5-5 sha256=531d366493935b0f44ddad524fb949176bc859308f5f17a6ee1af7e271303fed
219 passed in 2.96s
