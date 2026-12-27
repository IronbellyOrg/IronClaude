argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_protected.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py -q -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=3 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-052647/t4-test-5-20261227T053300Z-45121531.log sha256=4512153197b18baba9e2a4b502ed8c132e1471fd48f439878a93773bb3e238a6 bytes=180 lines=3 redactions=0
@@ raw 3-3 sha256=1653ceeb774d3945b80ffd4e468538d74b656d13d9368723f2c5a31e3b2fdeaa
143 passed in 1.70s
