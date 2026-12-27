argv: uv run pytest tests/skills -q -k issue_estimate -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=21 of=41 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-164028/t3-test-1-20261227T170156Z-062be2e7.log sha256=062be2e7216aa6f5d5d7a5aded955af3258d1f7cf32b7f8bf0ea8693e4740b4a bytes=3057 lines=41 redactions=0
@@ raw 15-30 sha256=e38d61fc6ba21cf44621347a8a8e1caf3837ea502d496f67c64094efed2e6947
=================================== FAILURES ===================================
_____ test_a_piece_id_that_forges_a_headline_line_is_refused[Complexity:] ______
tests/skills/test_issue_estimate_lookup.py:261: in test_a_piece_id_that_forges_a_headline_line_is_refused
    assert result["valid"] is False
           ^^^^^^^^^^^^^^^
E   TypeError: string indices must be integers, not 'str'
_ test_a_piece_id_that_forges_a_headline_line_is_refused[spec-route:brainstorm] _
tests/skills/test_issue_estimate_lookup.py:261: in test_a_piece_id_that_forges_a_headline_line_is_refused
    assert result["valid"] is False
           ^^^^^^^^^^^^^^^
E   TypeError: string indices must be integers, not 'str'
________ test_a_piece_id_that_forges_a_headline_line_is_refused[Type:] _________
tests/skills/test_issue_estimate_lookup.py:261: in test_a_piece_id_that_forges_a_headline_line_is_refused
    assert result["valid"] is False
           ^^^^^^^^^^^^^^^
E   TypeError: string indices must be integers, not 'str'
@@ raw 37-41 sha256=9004a5ef79bacf3dd20aee1e2b4c21c8ca03ae26d60b0724d19ff439fb3c4461
=========================== short test summary info ============================
FAILED tests/skills/test_issue_estimate_lookup.py::test_a_piece_id_that_forges_a_headline_line_is_refused[Complexity:]
FAILED tests/skills/test_issue_estimate_lookup.py::test_a_piece_id_that_forges_a_headline_line_is_refused[spec-route:brainstorm]
FAILED tests/skills/test_issue_estimate_lookup.py::test_a_piece_id_that_forges_a_headline_line_is_refused[Type:]
3 failed, 550 passed, 10546 deselected, 1 warning in 27.12s
