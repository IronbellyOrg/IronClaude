argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=19 of=20 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-045454/t3-red-2-20261227T045534Z-267b139d.log sha256=267b139d21032930a4fe8117f259fe9cafa2ad8e8b2d7cccfe7e4d3e29cee4a4 bytes=1376 lines=20 redactions=0
@@ raw 2-20 sha256=ca910343c69d8d8aeffc59158c7ebbf9b382eb6bfe706688c4692aa24e0b33da
=================================== FAILURES ===================================
___ test_closing_text_rules[The fix should improve startup time.-signals21] ____
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py:72: in test_closing_text_rules
    assert counted(judge.judge(say(folder(tmp_path), text))) == signals
E   AssertionError: assert ['question-request'] == []
E     
E     Left contains one more item: 'question-request'
E     Use -v to get more diff
_ test_closing_text_rules[The check is `x = a\nif b? c` as written.\nDone.-signals23] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py:72: in test_closing_text_rules
    assert counted(judge.judge(say(folder(tmp_path), text))) == signals
E   AssertionError: assert ['question-plain'] == []
E     
E     Left contains one more item: 'question-plain'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py::test_closing_text_rules[The fix should improve startup time.-signals21]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py::test_closing_text_rules[The check is `x = a\nif b? c` as written.\nDone.-signals23]
2 failed, 44 passed in 1.21s
