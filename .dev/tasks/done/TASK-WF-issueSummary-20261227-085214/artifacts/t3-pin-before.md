argv: uv run pytest tests/docs/test_retired_docs_absent.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=9 of=16 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-085214/t3-pin-before-20261227T093411Z-ed5829d4.log sha256=ed5829d4c3ee2d03657d1771d4c6dc2040ab8833514a640a91661490a640e5e9 bytes=1268 lines=16 redactions=0
@@ raw 2-7 sha256=1098a5a170043f30c45f2f381dadbf7de82837311aa501b8df7b614b9600e9bf
=================================== FAILURES ===================================
_________________________ test_retired_files_are_gone __________________________
tests/docs/test_retired_docs_absent.py:39: in test_retired_files_are_gone
    assert not present, present
E   AssertionError: ['agents', 'commands', 'skills', '.claude-plugin']
E   assert not ['agents', 'commands', 'skills', '.claude-plugin']
@@ raw 14-16 sha256=bb1f99599941743a09e818dd9c1152cf842ad4348bdeff6d522e6b4480cfbbb9
=========================== short test summary info ============================
FAILED tests/docs/test_retired_docs_absent.py::test_retired_files_are_gone - ...
1 failed, 1 passed, 1 warning in 0.22s
