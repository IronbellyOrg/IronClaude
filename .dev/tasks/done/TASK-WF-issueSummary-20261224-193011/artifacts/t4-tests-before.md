argv: uv run pytest tests/evidence/test_redaction.py -q -p no:cacheprovider --tb=line -k 'web_token or token_lead'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=44 of=51 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261224-193011/t4-tests-before-20261224T200609Z-c85e7ab3.log sha256=c85e7ab3b3910ab24e41b9b86c7278ab55113d3f3844891b0bb18331ab211dd4 bytes=4634 lines=51 redactions=unknown
@@ raw 2-38 sha256=1e1da581df26affdd7fb29369d9c6bcba4e0fc8ffe81a5678ce524183307290e
=================================== FAILURES ===================================
E   AssertionError: assert ',,,,,,,,,,,,...,,,,,,,,,,,,,' == ',,,,,,,,,,,,...,,,,,,,,,,,,,'
      
      Skipping 982566 identical leading characters in diff, use -v to show
      - ,,,,,,,,,,[redacted:jwt] ,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,
      + ,,,,,,,,,,eyJaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.eyJbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb...
      
      ...Full output truncated, use '-vv' to show
/home/coder/workspaces/worktrees/IronClaude/issue-1701/tests/evidence/test_redaction.py:304: AssertionError: assert ',,,,,,,,,,,,...,,,,,,,,,,,,,' == ',,,,,,,,,,,,...,,,,,,,,,,,,,'
E   AssertionError: 1
    assert ',eyJaaaaaaaa... done\nnext\n' == ',[redacted:jwt] done\nnext\n'
      
      - ,[redacted:jwt] done
      + ,[redacted:jwt] done
        next
/home/coder/workspaces/worktrees/IronClaude/issue-1701/tests/evidence/test_redaction.py:325: AssertionError: 1
E   AssertionError: 1
    assert ',eyJaaaaaaaa... done\nnext\n' == ',[redacted:jwt] done\nnext\n'
      
      - ,[redacted:jwt] done
      + ,[redacted:jwt] done
        next
/home/coder/workspaces/worktrees/IronClaude/issue-1701/tests/evidence/test_redaction.py:325: AssertionError: 1
E   AssertionError: 1
    assert ',eyJaaaaaaaa... done\nnext\n' == ',[redacted:jwt] done\nnext\n'
      
      + ,eyJaaaaaaaaaaaaaaaaaaaaaaaaaaa.eyJbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb...
      
      ...Full output truncated, use '-vv' to show
/home/coder/workspaces/worktrees/IronClaude/issue-1701/tests/evidence/test_redaction.py:336: AssertionError: 1
E   AssertionError: 1
    assert ',[redacted:s... done\nnext\n' == ',[redacted:jwt] done\nnext\n'
      
      + ,[redacted:sk-key].eyJbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb...
      
      ...Full output truncated, use '-vv' to show
/home/coder/workspaces/worktrees/IronClaude/issue-1701/tests/evidence/test_redaction.py:336: AssertionError: 1
@@ raw 45-51 sha256=ffe373484ec098fb5816aeaaf2cea598ad3c19d36e35181ef5bf1cc302eabeb2
=========================== short test summary info ============================
FAILED tests/evidence/test_redaction.py::test_a_very_large_web_token_across_a_read_edge_is_removed
FAILED tests/evidence/test_redaction.py::test_an_unfinished_web_token_is_carried_whole[cut-in-the-header]
FAILED tests/evidence/test_redaction.py::test_an_unfinished_web_token_is_carried_whole[cut-after-the-payload-eyj]
FAILED tests/evidence/test_redaction.py::test_a_web_token_longer_than_the_cap_is_removed_unseen[alone]
FAILED tests/evidence/test_redaction.py::test_a_web_token_longer_than_the_cap_is_removed_unseen[sk-key]
5 failed, 1 passed, 166 deselected, 1 warning in 0.22s
