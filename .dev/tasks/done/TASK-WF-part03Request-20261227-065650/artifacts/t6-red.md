argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_b_purity.py .dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=41 of=44 truncated=no
raw: .dev/evidence/TASK-WF-part03Request-20261227-065650/t6-red-20261227T084053Z-5688ed51.log sha256=5688ed51fa07c71870c929eb5d90a0f12a1de1d0ea7eb423e4654b1134356544 bytes=4149 lines=44 redactions=0
@@ raw 4-44 sha256=6df1d68393b6e739175d7e113ef9944e4c64ebf3bd305b9525f0fffcf7404dff
=================================== FAILURES ===================================
_____________________ test_the_readme_names_each_new_file ______________________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_b_purity.py:63: in test_the_readme_names_each_new_file
    assert [path for path in ADDED if path not in readme] == []
E   AssertionError: assert ['ftd/find_pr...ove.txt', ...] == []
E     
E     Left contains 13 more items, first extra item: 'ftd/find_prompt.py'
E     Use -v to get more diff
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
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_b_purity.py::test_the_readme_names_each_new_file
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py::test_joined_spellings_and_words_after_a_run_of_capitals_protect[See access_control here.]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py::test_joined_spellings_and_words_after_a_run_of_capitals_protect[See accessControl here.]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py::test_joined_spellings_and_words_after_a_run_of_capitals_protect[The access-control rule is off.]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py::test_joined_spellings_and_words_after_a_run_of_capitals_protect[HTTPUnauthorized is ignored.]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py::test_joined_spellings_and_words_after_a_run_of_capitals_protect[The HTTPToken is printed.]
6 failed, 148 passed in 1.15s
