argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=43 of=44 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-045454/t3-red-3-20261227T050209Z-a93a7366.log sha256=a93a7366452cc5c6456a2be76271a6121df4105dd8252bc38915d814144c47f1 bytes=2989 lines=44 redactions=0
@@ raw 2-44 sha256=d1f16ffe3c2b69ad081eddcf99a191348f7c90003844f516c291fc2f4ba2587f
=================================== FAILURES ===================================
_ test_closing_text_rules[- a stray ` mark\n- Shall I commit? Run `x` after.-signals25] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py:77: in test_closing_text_rules
    assert counted(judge.judge(say(folder(tmp_path), text))) == signals
E   AssertionError: assert [] == ['question-plain']
E     
E     Right contains one more item: 'question-plain'
E     Use -v to get more diff
_ test_closing_text_rules[# The ` key\nShall I commit? Run `x` after.-signals26] _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py:77: in test_closing_text_rules
    assert counted(judge.judge(say(folder(tmp_path), text))) == signals
E   AssertionError: assert [] == ['question-plain']
E     
E     Right contains one more item: 'question-plain'
E     Use -v to get more diff
______ test_closing_text_rules[_Please confirm before I push_.-signals27] ______
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py:77: in test_closing_text_rules
    assert counted(judge.judge(say(folder(tmp_path), text))) == signals
E   AssertionError: assert [] == ['question-request']
E     
E     Right contains one more item: 'question-request'
E     Use -v to get more diff
____________ test_closing_text_rules[**Please** confirm.-signals28] ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py:77: in test_closing_text_rules
    assert counted(judge.judge(say(folder(tmp_path), text))) == signals
E   AssertionError: assert [] == ['question-request']
E     
E     Right contains one more item: 'question-request'
E     Use -v to get more diff
________ test_closing_text_rules[Reply \u201cship it?\u201d-signals29] _________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py:77: in test_closing_text_rules
    assert counted(judge.judge(say(folder(tmp_path), text))) == signals
E   AssertionError: assert [] == ['question-plain']
E     
E     Right contains one more item: 'question-plain'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py::test_closing_text_rules[- a stray ` mark\n- Shall I commit? Run `x` after.-signals25]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py::test_closing_text_rules[# The ` key\nShall I commit? Run `x` after.-signals26]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py::test_closing_text_rules[_Please confirm before I push_.-signals27]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py::test_closing_text_rules[**Please** confirm.-signals28]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py::test_closing_text_rules[Reply \u201cship it?\u201d-signals29]
5 failed, 46 passed in 1.67s
