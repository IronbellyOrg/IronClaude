argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/tests -p no:cacheprovider -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=12 of=16 truncated=no
raw: .dev/evidence/TASK-WF-ruleCheck-20261227-080425/t1-tests-2-20261227T081625Z-a92b0c1e.log sha256=a92b0c1e0a9839e368468ee84523d47f26b5e60ce016c3497fd2a3274bbd3603 bytes=1475 lines=16 redactions=0
@@ raw 5-16 sha256=2f6433e66eb47f48574f0a15a19498429f92b3912336c42e96f63f18cc0c9c02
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
1 failed, 280 passed in 0.97s
