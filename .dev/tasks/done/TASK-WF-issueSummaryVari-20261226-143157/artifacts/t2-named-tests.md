argv: uv run pytest tests/review/test_review_handoff_no_secret_files.py tests/review/test_review_handoff_policy.py tests/review/test_review_handoff_safety.py::test_stuck_text_becomes_unscannable_after_three_passes -v -p no:cacheprovider
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=8 of=52 truncated=no
raw: .dev/evidence/TASK-WF-issueSummaryVari-20261226-143157/t2-named-tests-20261226T163318Z-92fdfba2.log sha256=92fdfba2320cf77cb496562a65b290d5e3ba40eb1cf642dfe95a1fa25d213d17 bytes=4844 lines=52 redactions=0
@@ raw 1-7 sha256=dd2830a4c768f3c3b263f08c94538c40126e88d16ee9ceea3bdbab09fe528ad2
============================= test session starts ==============================
platform linux -- Python 3.12.13, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1930/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1930
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 36 items
@@ raw 52-52 sha256=a94a757bdbfc4bcedb7ea6adce72caabef55aad1a36a0e03865d0c4dd0b4437b
======================== 36 passed, 1 warning in 28.65s ========================
