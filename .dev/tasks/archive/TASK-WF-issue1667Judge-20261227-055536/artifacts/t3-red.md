argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=10 of=11 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-043637/t3-red-20261227T044749Z-a069ae5f.log sha256=a069ae5f04cfaef9a33c8b0fcebbcded8292459001e3ee4604ad3d70320eddae bytes=735 lines=11 redactions=0
@@ raw 2-11 sha256=4ac7fc5d62a41e7a66dc4ecc5146f2e1c9c3601c54663806a2e02b46bc49b9ea
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py _
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py:58: in <module>
    *[(f"Well, {p.upper()} it.", ["question-request"]) for p in judge.PHRASES],
                                                                ^^^^^^^^^^^^^
E   AttributeError: module 'judge' has no attribute 'PHRASES'
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py - A...
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.15s
