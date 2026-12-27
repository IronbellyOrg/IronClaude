argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=60 of=61 truncated=no
raw: .dev/evidence/TASK-WF-part05Request-20261227-150617/t3-red-20261227T152350Z-38847452.log sha256=3884745276d5c52f91f678a7cbce6e834aeff4ef4b92317f2595230d39871d93 bytes=5050 lines=61 redactions=0
@@ raw 2-61 sha256=ffdbd4ff49b340c4b4b1ab10cb92cee6dd6fdcfc01fa91dadcca197a8a826b40
=================================== FAILURES ===================================
_ test_the_listing_shows_every_marker_in_file_name_order_with_its_committed_outcome _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:431: in test_the_listing_shows_every_marker_in_file_name_order_with_its_committed_outcome
    assert outcomes(made) == [("a-study", "no result"), ("b-study", "no result")]
           ^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:425: in outcomes
    return [(found["study"], found["outcome"]) for found in freeze.listing(tree.experiment)]
                                                            ^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'listing'
_______________ test_a_repository_with_no_commit_shows_no_result _______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:444: in test_a_repository_with_no_commit_shows_no_result
    assert outcomes(tree) == [("a-study", "no result")]
           ^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:425: in outcomes
    return [(found["study"], found["outcome"]) for found in freeze.listing(tree.experiment)]
                                                            ^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'listing'
___________ test_outside_a_git_repository_the_listing_reads_the_disk ___________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:450: in test_outside_a_git_repository_the_listing_reads_the_disk
    assert outcomes(tree) == [("a-study", "PASS"), ("b-study", "no result")]
           ^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:425: in outcomes
    return [(found["study"], found["outcome"]) for found in freeze.listing(tree.experiment)]
                                                            ^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'listing'
____ test_a_repository_that_git_cannot_read_is_an_error_and_not_a_disk_read ____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:456: in test_a_repository_that_git_cannot_read_is_an_error_and_not_a_disk_read
    with pytest.raises(freeze.BadInput):
                       ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'BadInput'
_________ test_a_marker_that_is_not_a_marker_stops_the_listing[value0] _________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:463: in test_a_marker_that_is_not_a_marker_stops_the_listing
    with pytest.raises(freeze.BadInput):
                       ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'BadInput'
_________ test_a_marker_that_is_not_a_marker_stops_the_listing[value1] _________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:463: in test_a_marker_that_is_not_a_marker_stops_the_listing
    with pytest.raises(freeze.BadInput):
                       ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'BadInput'
_________ test_a_marker_that_is_not_a_marker_stops_the_listing[value2] _________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:463: in test_a_marker_that_is_not_a_marker_stops_the_listing
    with pytest.raises(freeze.BadInput):
                       ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'BadInput'
_________ test_a_marker_that_is_not_a_marker_stops_the_listing[value3] _________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:463: in test_a_marker_that_is_not_a_marker_stops_the_listing
    with pytest.raises(freeze.BadInput):
                       ^^^^^^^^^^^^^^^
E   AttributeError: module 'ftd.freeze' has no attribute 'BadInput'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_the_listing_shows_every_marker_in_file_name_order_with_its_committed_outcome
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_repository_with_no_commit_shows_no_result
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_outside_a_git_repository_the_listing_reads_the_disk
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_repository_that_git_cannot_read_is_an_error_and_not_a_disk_read
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_marker_that_is_not_a_marker_stops_the_listing[value0]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_marker_that_is_not_a_marker_stops_the_listing[value1]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_marker_that_is_not_a_marker_stops_the_listing[value2]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_marker_that_is_not_a_marker_stops_the_listing[value3]
8 failed, 64 passed in 1.94s
