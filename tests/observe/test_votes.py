import stat

from superclaude.cli.observe.votes import append_vote, load_votes

AT = "2027-01-02T10:00:00+00:00"


def test_latest_line_wins_and_runs_stay_separate(tmp_path):
    path = tmp_path / "state" / "votes.jsonl"
    append_vote(path, "run-a", "m1", True, AT)
    append_vote(path, "run-b", "m1", True, AT)
    append_vote(path, "run-a", "m1", False, AT)
    assert load_votes(path) == {("run-a", "m1"): False, ("run-b", "m1"): True}
    assert stat.S_IMODE(path.stat().st_mode) == 0o600


def test_bad_lines_are_skipped_and_a_torn_line_does_not_eat_the_next(tmp_path):
    path = tmp_path / "votes.jsonl"
    path.write_bytes(
        b"\xff\n[1]\n"
        b'{"runId": "r", "id": "m0", "rightCall": "yes"}\n'
        b'{"runId": 1, "id": "m0", "rightCall": true}\n'
        b'{"runId": "r", "id": null, "rightCall": true}\n'
        b'{"runId": "r", "id": "m1", "rightCall": true}\n'
        b'{"runId": "r", "id'
    )
    path.chmod(0o644)
    before = path.read_bytes()
    append_vote(path, "r", "m2", False, AT)
    assert load_votes(path) == {("r", "m1"): True, ("r", "m2"): False}
    assert path.read_bytes().startswith(before)
    assert stat.S_IMODE(path.stat().st_mode) == 0o600


def test_an_unreadable_path_loads_as_empty(tmp_path):
    blocker = tmp_path / "file"
    blocker.write_text("x")
    assert load_votes(blocker / "votes.jsonl") == {}
    assert load_votes(tmp_path / "missing.jsonl") == {}
    assert load_votes(tmp_path) == {}
