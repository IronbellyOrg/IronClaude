argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/tests -q -p no:cacheprovider --tb=short
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=8 of=12 truncated=no
raw: .dev/evidence/TASK-WF-exploreRecorderG-20261227-070122/t1-tests-20261227T071358Z-659be4bd.log sha256=659be4bd99af7667ec2e7105c124933de94b1da3e58fa60437754b172fc0e092 bytes=1025 lines=12 redactions=0
@@ raw 5-12 sha256=24d66b6a1b574d6d6a78efbc360c5ec58cf7843afd6c5a8f295132d3b289ee87
=================================== FAILURES ===================================
_______________ test_no_file_imports_a_network_or_process_module _______________
.dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py:109: in test_no_file_imports_a_network_or_process_module
    assert not {path.name: sorted(_imports(path) & banned) for path in files if _imports(path) & banned}
E   AssertionError: assert not {'test_explore.py': ['subprocess']}
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_incomplete_privacy.py::test_no_file_imports_a_network_or_process_module
1 failed, 269 passed in 1.39s
