argv: uv run pytest tests/hooks/test_launch_job_identity.py::test_signal_cancellation_cleans_ordinary_descendants_only -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=28 of=37 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-025418/t1-fault-20261227T041458Z-90091b62.log sha256=90091b629aae9a5c334f3f3efe51edb4b3da3615ddf5c3f79341335648c348fe bytes=2494 lines=37 redactions=0
@@ raw 1-7 sha256=6f14410e7dbb164da63ac3a56474c02ccf5d6f9f09812a09cc4ccf9e0a4af635
============================= test session starts ==============================
platform linux -- Python 3.12.13, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1953
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collected 3 items
@@ raw 11-26 sha256=2afe2cf08a7aec6373e6b250e9ffe921eb96abda8099847c683c4190e2b69e7d
=================================== FAILURES ===================================
________ test_signal_cancellation_cleans_ordinary_descendants_only[15] _________
tests/hooks/test_launch_job_identity.py:496: in test_signal_cancellation_cleans_ordinary_descendants_only
    child = int(ready.read_text())
            ^^^^^^^^^^^^^^^^^^^^^^
E   ValueError: invalid literal for int() with base 10: ''
_________ test_signal_cancellation_cleans_ordinary_descendants_only[2] _________
tests/hooks/test_launch_job_identity.py:496: in test_signal_cancellation_cleans_ordinary_descendants_only
    child = int(ready.read_text())
            ^^^^^^^^^^^^^^^^^^^^^^
E   ValueError: invalid literal for int() with base 10: ''
_________ test_signal_cancellation_cleans_ordinary_descendants_only[1] _________
tests/hooks/test_launch_job_identity.py:496: in test_signal_cancellation_cleans_ordinary_descendants_only
    child = int(ready.read_text())
            ^^^^^^^^^^^^^^^^^^^^^^
E   ValueError: invalid literal for int() with base 10: ''
@@ raw 33-37 sha256=0cb31b00a68c69ca54f8561cbb03f1510d57157fd157aaad8fa8a63853193621
=========================== short test summary info ============================
FAILED tests/hooks/test_launch_job_identity.py::test_signal_cancellation_cleans_ordinary_descendants_only[15]
FAILED tests/hooks/test_launch_job_identity.py::test_signal_cancellation_cleans_ordinary_descendants_only[2]
FAILED tests/hooks/test_launch_job_identity.py::test_signal_cancellation_cleans_ordinary_descendants_only[1]
========================= 3 failed, 1 warning in 1.67s =========================
