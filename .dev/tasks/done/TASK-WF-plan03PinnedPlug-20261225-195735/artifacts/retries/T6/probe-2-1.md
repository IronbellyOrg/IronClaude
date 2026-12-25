3103ad59d287e9c1649380148a196a1742355dc2

## family: parity-difference-wording

defect form: delivered text says the two Orca checks differ only when a non-object entry comes before the `orca-cli` object, while they also differ when it comes after it; and one test docstring says both give the same candidate wherever the original returns.

command: grep -n -E -e "before an|before any|[Oo]ne (pinned )?difference|where the original returns|beside an" -- src/superclaude/cli/issue_watch/launch.py tests/issue_watch/test_find_orca_parity.py src/superclaude/cli/install_user_setup.py

before:
src/superclaude/cli/issue_watch/launch.py:132:"""The sentence of Orca's local replay refusal, thrown before any host call (UNVERIFIED
src/superclaude/cli/issue_watch/launch.py:321:    difference left: for a list with a non-dict element beside an ``orca-cli``
tests/issue_watch/test_find_orca_parity.py:13:(``_SAME_RESULT``). One difference is left and pinned: for a list with a non-dict
tests/issue_watch/test_find_orca_parity.py:14:element before an ``orca-cli`` dict the original skips that element and accepts
tests/issue_watch/test_find_orca_parity.py:151:    """AC-25 FR-013 NFR-014: both give the same candidate where the original returns."""
tests/issue_watch/test_find_orca_parity.py:191:    """AC-25 FR-013 NFR-014 C19: the one pinned difference between the two.

after:
src/superclaude/cli/issue_watch/launch.py:132:"""The sentence of Orca's local replay refusal, thrown before any host call (UNVERIFIED
src/superclaude/cli/issue_watch/launch.py:321:    difference left: for a list with a non-dict element beside an ``orca-cli``
tests/issue_watch/test_find_orca_parity.py:13:(``_SAME_RESULT``). One difference is left and pinned: for a list that holds a
tests/issue_watch/test_find_orca_parity.py:14:non-dict element beside an ``orca-cli`` dict, before it or after it, the original
tests/issue_watch/test_find_orca_parity.py:198:    """AC-25 FR-013 NFR-014 C19: the one pinned difference between the two.

coupled sites:
- tests/issue_watch/test_find_orca_parity.py:13-14 (the module docstring: "before" becomes "beside, before or after").
- tests/issue_watch/test_find_orca_parity.py:151 (the docstring of the `_SAME_RESULT` test: it names the table instead of "where the original returns").
- tests/issue_watch/test_find_orca_parity.py:186-202 (the test that pins the difference and its docstring: it runs both orders, so the sentence is tested as written).
- src/superclaude/cli/issue_watch/launch.py:321 already says "beside"; it stays as written. launch.py:132 is an unrelated hit outside the task's text and is not edited.
