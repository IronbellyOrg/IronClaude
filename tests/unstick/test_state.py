"""The sender's state file (issue 1264)."""

from __future__ import annotations

import pytest

from superclaude.cli.unstick import proof
from superclaude.cli.unstick.state import FILE_NAME, Damaged, SenderState
from tests.sweep.test_classify import path_b  # noqa: F401  (fixture, used by name)

from .scans import NOW, SID, key_of, scan


def test_a_step_is_on_disk_before_a_crash(tmp_path):
    state = SenderState.load(tmp_path)
    state.record_step("k", SID, "escape-1", NOW)
    again = SenderState.load(tmp_path)
    assert (again.has_step("k"), again.steps("k")) == (True, ["escape-1"])
    assert again.unfinished() == ("k",)
    assert again.record().attempts == {SID: NOW}
    again.close("k", "resumed")
    last = SenderState.load(tmp_path)
    assert (last.unfinished(), last.outcome("k")) == ((), "resumed")
    assert last.record().stepped == {"k"}


@pytest.mark.parametrize(
    "text",
    [
        "{not json",
        "[]",
        '{"marks": {}}',
        b"\xff".decode("latin-1"),
        '{"marks": {}, "incidents": {}, "attempts": {}, "failed": [{}]}',
        '{"marks": {"k": 1}, "incidents": {}, "attempts": {}, "failed": []}',
        '{"marks": {}, "incidents": {"k": {"steps": [1], "outcome": null}},'
        ' "attempts": {}, "failed": []}',
    ],
)
def test_a_damaged_file_is_reported_and_never_overwritten(tmp_path, text):
    path = tmp_path / FILE_NAME
    path.write_text(text, encoding="latin-1")
    before = path.read_bytes()
    for _tick in range(2):
        state = SenderState.load(tmp_path)
        assert state.damaged
        with pytest.raises(Damaged):
            state.record()  # no record, so no candidate
        with pytest.raises(Damaged):
            state.record_step("k", SID, "escape-1", NOW)
        with pytest.raises(Damaged):
            state.store_scan(())
    assert path.read_bytes() == before


@pytest.mark.usefixtures("path_b")
def test_the_marks_of_one_tick_are_the_previous_scan_of_the_next(tmp_path):
    output = scan()
    state = SenderState.load(tmp_path)
    first = proof.decide(output, state.record(), NOW)
    assert first[0].reason == "not_marked_on_previous_scan"
    state.store_scan(first)
    state.set_failed([key_of(output)])
    record = SenderState.load(tmp_path).record()
    assert record.marks == {key_of(output): True}
    assert record.failed == {key_of(output)}
    assert proof.decide(output, record, NOW)[0].verdict == proof.CANDIDATE
