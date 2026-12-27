argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/tests -p no:cacheprovider -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=12 of=16 truncated=no
raw: .dev/evidence/TASK-WF-ruleCheck-20261227-080425/t1-tests-20261227T081613Z-1c8d8248.log sha256=1c8d82489caf9890a7f60383c8e1f7044c475be836304f3d3ef63a057f5bba97 bytes=1476 lines=16 redactions=0
@@ raw 5-16 sha256=490704aa5f7da751d3ff1b8ec628ff6d9dd263f4c3a0888e919fc84220c607ef
=================================== FAILURES ===================================
__ test_a_broken_line_raises_naming_file_and_line_only[["PLANTED-TEXT-1666"]] __
.dev/eval-workspaces/exp-cost-recording/tests/test_savedsum.py:68: in test_a_broken_line_raises_naming_file_and_line_only
    assert caught.value.__cause__ is None and caught.value.__suppress_context__
E   AssertionError: assert (None is None and False)
E    +  where None = SavedSumError('s.jsonl:2: record is not a mapping').__cause__
E    +    where SavedSumError('s.jsonl:2: record is not a mapping') = <ExceptionInfo SavedSumError('s.jsonl:2: record is not a mapping') tblen=3>.value
E    +  and   False = SavedSumError('s.jsonl:2: record is not a mapping').__suppress_context__
E    +    where SavedSumError('s.jsonl:2: record is not a mapping') = <ExceptionInfo SavedSumError('s.jsonl:2: record is not a mapping') tblen=3>.value
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_savedsum.py::test_a_broken_line_raises_naming_file_and_line_only[["PLANTED-TEXT-1666"]]
1 failed, 280 passed in 13.83s
