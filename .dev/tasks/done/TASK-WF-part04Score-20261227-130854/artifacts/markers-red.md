argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_score.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=17 of=18 truncated=no
raw: .dev/evidence/TASK-WF-part04Score-20261227-130854/markers-red-20261227T135927Z-04af0d6e.log sha256=04af0d6e65a62af7b82327084b3491fa46e3a1c21a1b58624e99963ace16d939 bytes=1444 lines=18 redactions=0
@@ raw 2-18 sha256=fd1f4b122a8cec487c81b2b993240e2b74cb77d623cac8106411880bafc51d66
=================================== FAILURES ===================================
__________ test_the_output_never_overwrites_a_saved_record[<lambda>8] __________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_score.py:207: in test_the_output_never_overwrites_a_saved_record
    assert saved.run(path) == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = run(PosixPath('/tmp/pytest-of-coder/pytest-4635/test_the_output_never_overwrit12/markers/new.json'))
E    +    where run = <test_score.Saved object at 0x7c361d6385d0>.run
__________ test_the_output_never_overwrites_a_saved_record[<lambda>9] __________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_score.py:207: in test_the_output_never_overwrites_a_saved_record
    assert saved.run(path) == 2
E   AssertionError: assert 0 == 2
E    +  where 0 = run(PosixPath('/tmp/pytest-of-coder/pytest-4635/test_the_output_never_overwrit13/markers/new.md'))
E    +    where run = <test_score.Saved object at 0x7c361d67e8d0>.run
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_score.py::test_the_output_never_overwrites_a_saved_record[<lambda>8]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_score.py::test_the_output_never_overwrites_a_saved_record[<lambda>9]
2 failed, 41 passed in 11.53s
