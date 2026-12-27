import json

import common
import pytest

FLAG = {"id": "f1", "kind": "skip", "where": "a.py:1", "evidence": "added skip"}
ROW = {
    "check": "weaker_tests", "case": "c1", "role": "scored", "state": "ok", "reason": "",
    "outcome": "flagged", "flags": [FLAG], "seconds": 1.5, "freeze": "abc",
}


@pytest.mark.parametrize("bad", [
    {k: v for k, v in ROW.items() if k != "reason"},
    {**ROW, "extra": 1},
    {**ROW, "role": "other"},
    {**ROW, "state": "done"},
    {**ROW, "flags": [{k: v for k, v in FLAG.items() if k != "where"}]},
], ids=["missing", "extra", "role", "state", "flag"])
def test_a_bad_row_is_refused_and_the_file_unchanged(tmp_path, bad):
    path = tmp_path / "rows.jsonl"
    common.write_row(path, ROW)
    before = path.read_bytes()
    with pytest.raises(ValueError):
        common.write_row(path, {**bad, "case": "c2"})
    assert path.read_bytes() == before


def test_one_ok_row_per_case_and_freeze(tmp_path):
    path = tmp_path / "rows.jsonl"
    common.write_row(path, {**ROW, "state": "broken"})
    common.write_row(path, ROW)
    with pytest.raises(ValueError):
        common.write_row(path, ROW)
    common.write_row(path, {**ROW, "freeze": "def"})
    states = [json.loads(line)["state"] for line in path.read_text().splitlines()]
    assert states == ["broken", "ok", "ok"]
