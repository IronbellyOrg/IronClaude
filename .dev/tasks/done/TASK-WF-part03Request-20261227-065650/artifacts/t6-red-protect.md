argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=33 of=36 truncated=no
raw: .dev/evidence/TASK-WF-part03Request-20261227-065650/t6-red-protect-20261227T082850Z-45aa975f.log sha256=45aa975f11d67c0ad416779d8657713f66b4f9bdda63c41397d9693cb80265fb bytes=3600 lines=36 redactions=0
@@ raw 4-36 sha256=cdda0001a6aac872fb0f125ef96f56c27f07e0422855ad20cac86991cc49d3c0
=================================== FAILURES ===================================
_ test_joined_spellings_and_words_after_a_run_of_capitals_protect[See access_control here.] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py:161: in test_joined_spellings_and_words_after_a_run_of_capitals_protect
    assert "wordlist" in signals(HEAD + claim)
E   AssertionError: assert 'wordlist' in []
E    +  where [] = signals(('F1.1 ac=scope at=a.py:3 anchor=a.py:3 chk=n,n,n,n safety=n family=f fix=none: ' + 'See access_control here.'))
_ test_joined_spellings_and_words_after_a_run_of_capitals_protect[See accessControl here.] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py:161: in test_joined_spellings_and_words_after_a_run_of_capitals_protect
    assert "wordlist" in signals(HEAD + claim)
E   AssertionError: assert 'wordlist' in []
E    +  where [] = signals(('F1.1 ac=scope at=a.py:3 anchor=a.py:3 chk=n,n,n,n safety=n family=f fix=none: ' + 'See accessControl here.'))
_ test_joined_spellings_and_words_after_a_run_of_capitals_protect[The access-control rule is off.] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py:161: in test_joined_spellings_and_words_after_a_run_of_capitals_protect
    assert "wordlist" in signals(HEAD + claim)
E   AssertionError: assert 'wordlist' in []
E    +  where [] = signals(('F1.1 ac=scope at=a.py:3 anchor=a.py:3 chk=n,n,n,n safety=n family=f fix=none: ' + 'The access-control rule is off.'))
_ test_joined_spellings_and_words_after_a_run_of_capitals_protect[HTTPUnauthorized is ignored.] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py:161: in test_joined_spellings_and_words_after_a_run_of_capitals_protect
    assert "wordlist" in signals(HEAD + claim)
E   AssertionError: assert 'wordlist' in []
E    +  where [] = signals(('F1.1 ac=scope at=a.py:3 anchor=a.py:3 chk=n,n,n,n safety=n family=f fix=none: ' + 'HTTPUnauthorized is ignored.'))
_ test_joined_spellings_and_words_after_a_run_of_capitals_protect[The HTTPToken is printed.] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py:161: in test_joined_spellings_and_words_after_a_run_of_capitals_protect
    assert "wordlist" in signals(HEAD + claim)
E   AssertionError: assert 'wordlist' in []
E    +  where [] = signals(('F1.1 ac=scope at=a.py:3 anchor=a.py:3 chk=n,n,n,n safety=n family=f fix=none: ' + 'The HTTPToken is printed.'))
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py::test_joined_spellings_and_words_after_a_run_of_capitals_protect[See access_control here.]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py::test_joined_spellings_and_words_after_a_run_of_capitals_protect[See accessControl here.]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py::test_joined_spellings_and_words_after_a_run_of_capitals_protect[The access-control rule is off.]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py::test_joined_spellings_and_words_after_a_run_of_capitals_protect[HTTPUnauthorized is ignored.]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py::test_joined_spellings_and_words_after_a_run_of_capitals_protect[The HTTPToken is printed.]
5 failed, 141 passed in 1.81s
