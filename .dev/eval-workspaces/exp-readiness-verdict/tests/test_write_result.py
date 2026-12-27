"""The written result: its counts come from the draw and the saved data."""

import json

import draw
import pytest
import replay
import write_result
from made_up import pull, thread
from test_draw import saved


def prepared(tmp_path, monkeypatch, wrong_pulls):
    """A folder as the real one: raw/census, draw/cases.json and count.json."""
    pulls = [
        pull(number=n, threads=[thread("augmentcode", 30, number=n)])
        if n <= wrong_pulls
        else pull(number=n)
        for n in range(1, 7)
    ]
    (tmp_path / "raw").mkdir()
    raw = saved(tmp_path / "raw", *pulls).rename(tmp_path / "raw" / "census")
    out = tmp_path / "draw"
    assert draw.main(["eligible", str(raw), "--out", str(out)], check=dict) == 0
    argv = ["cases", str(raw), "--out", str(out)]
    assert draw.main(argv, check=dict, frozen=out) == 0
    census = replay.count(replay.load(raw), draw.WINDOW_END, draw.COLLECTED)
    (tmp_path / "count.json").write_text(json.dumps(census))
    monkeypatch.chdir(tmp_path)


def broken():
    raise ValueError("manifest check failed")


@pytest.mark.parametrize("fault", ["hashes", "census", "cases", "count"])
def test_no_result_is_written_from_inputs_that_changed(tmp_path, monkeypatch, fault):
    prepared(tmp_path, monkeypatch, wrong_pulls=2)
    (tmp_path / "result.md").write_text("FAIL\n")
    if fault == "census":
        # A census replaced together with its checksum list.
        sums = tmp_path / "raw" / "census" / "SHA256SUMS"
        sums.write_text("".join(sums.read_text().splitlines(keepends=True)[1:]))
        (tmp_path / "raw" / "census" / "pr-1.json").unlink()
    if fault == "cases":
        listed = tmp_path / "draw" / "cases.json"
        body = json.loads(listed.read_text())
        body["cases"].pop()
        listed.write_text(json.dumps(body))
    if fault == "count":
        counted = tmp_path / "count.json"
        counted.write_text(json.dumps(json.loads(counted.read_text()) | {"count": 9}))
    check = broken if fault == "hashes" else dict
    with pytest.raises(ValueError, match="manifest check|differ"):
        write_result.main(check=check)
    assert not (tmp_path / "result.md").exists()


def test_the_result_states_the_counted_wrong_readies(tmp_path, monkeypatch):
    prepared(tmp_path, monkeypatch, wrong_pulls=2)
    write_result.main(check=dict)
    text = (tmp_path / "result.md").read_text()
    assert "\nFAIL\n" in text
    assert "A was wrong 2 time(s)" in text
    assert "A, 40 drawn: says ready 6, late review 2, wrong 2." in text
    assert "- 0 qualifying commits, 5 needed" in text


def test_no_fail_is_written_when_the_first_line_could_be_met(tmp_path, monkeypatch):
    prepared(tmp_path, monkeypatch, wrong_pulls=5)
    # An earlier run's FAIL must not survive a run that does not fail.
    (tmp_path / "result.md").write_text("FAIL\n")
    with pytest.raises(ValueError, match="could be met"):
        write_result.main(check=dict)
    assert not (tmp_path / "result.md").exists()
