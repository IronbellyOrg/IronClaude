argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=17 of=26 truncated=no
raw: .dev/evidence/TASK-WF-part03Request-20261227-065650/t2-green-2-20261227T072233Z-cab0665f.log sha256=cab0665f6435513d3aa8f5a0369b40f8fa5006559953062d3ddb1d39a1e47be0 bytes=1695 lines=26 redactions=0
@@ raw 10-26 sha256=09b503e70177e97e64dea5fbb2a2ccfe6aadda91c970e6e536428890502f2005
=================================== FAILURES ===================================
____ test_a_line_that_starts_with_a_fence_and_carries_text_is_never_dropped ____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_reply_find.py:103: in test_a_line_that_starts_with_a_fence_and_carries_text_is_never_dropped
    assert parse_find(reply) == REFUSED
E   AssertionError: assert Review(error=...logged.```'}]) == Review(error=..., findings=[])
E     
E     Omitting 1 identical items, use -vv to show
E     Differing attributes:
E     ['error', 'findings']
E     
E     Drill down into differing attribute error:
E       error: None != 'finding-no-answers'...
E     
E     ...Full output truncated, use '-vv' to show
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_reply_find.py::test_a_line_that_starts_with_a_fence_and_carries_text_is_never_dropped
1 failed, 609 passed in 32.40s
