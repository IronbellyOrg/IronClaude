0aeca64f8475be3b0569203a8e423e37d1b78240
family test-location: new Task 6 tests outside tests/issue_watch/test_cycle.py
cmd: git grep -n -F -e implement_coordinator_move -- tests
before:
tests/issue_watch/test_audit.py:87:    "implement_coordinator_move",
tests/issue_watch/test_audit.py:155:    "implement_coordinator_move": ("skip", 0),
ls untracked: tests/issue_watch/test_cycle_implement.py
coupled sites: conftest.py GhWorld advance_markers (stays)
after:
tests/issue_watch/test_audit.py:87:    "implement_coordinator_move",
tests/issue_watch/test_audit.py:155:    "implement_coordinator_move": ("skip", 0),
tests/issue_watch/test_cycle.py:5581:def test_an_advance_marker_newer_than_the_last_observation_ends_implement
tests/issue_watch/test_cycle.py:5588:    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_coord
