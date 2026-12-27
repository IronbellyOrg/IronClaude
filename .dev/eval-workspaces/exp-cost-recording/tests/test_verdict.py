"""The freeze over the 12 copied packages and the one scoring of the recorder (issue 1666, part 02)."""

import json
import shutil
from pathlib import Path

import builders as b
import pytest
import test_eligibility as made
from expcost import eligibility, verdict


@pytest.fixture(autouse=True)
def home(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path / "home"))


def walked(tmp_path, private="private", **one):
    """Twelve made-up packages walked into a private folder; `one` changes the newest of them."""
    for number in range(1, 12):
        made.make(tmp_path, number)
    made.make(tmp_path, 12, **one)
    folder = tmp_path / private
    got = eligibility.walk(tmp_path / "done", tmp_path / "projects", folder)
    assert got["count"] == 12
    return folder


def frozen(tmp_path, private):
    rules = tmp_path / "rules.md"
    rules.write_text("rule\n")
    record = tmp_path / "freeze.md"
    verdict.freeze(private, record, [rules])
    return record


def scored(tmp_path, private, record, name="verdict.md"):
    result = verdict.score(private, record, tmp_path / name)
    assert (tmp_path / name).is_file()
    return result


def a_copy(private):
    return sorted((private / "copies").rglob("s12.jsonl"))[0]


def refroze(private):
    """Write the walk's hashes again after a test changed a copy, as if the walk had copied that."""
    walk = json.loads((private / "walk.json").read_text())
    for row in walk["accepted"]:
        row["files"] = {name: eligibility.sha256(private / "copies" / name) for name in row["files"]}
    (private / "walk.json").write_text(json.dumps(walk))


def test_all_pass_gives_pass_with_a_helper_file_judged_only_as_part_of_its_session(tmp_path):
    private = walked(tmp_path, total=(7, 0, 0, 7), helper=made.p.turn("12-h", 5, 4))
    got = scored(tmp_path, private, frozen(tmp_path, private))
    assert got["verdict"] == "PASS" and got["hashes_still_match"] is True
    assert len(got["rows"]) == 12 and [row["result"] for row in got["rows"]] == ["pass"] * 12
    text = (tmp_path / "verdict.md").read_text()
    assert "PASS" in text and made.name(12) in text and b.MARKER not in text
    assert "above 3%" in text


def test_a_reply_removed_before_the_walk_gives_fail(tmp_path):
    private = walked(tmp_path, total=(4, 0, 0, 4))  # the session's replies add up to 3
    got = scored(tmp_path, private, frozen(tmp_path, private))
    assert got["verdict"] == "FAIL"
    assert [row["result"] for row in got["rows"]].count("fail") == 1


def test_a_session_without_a_total_gives_fail(tmp_path):
    private = walked(tmp_path)
    path = a_copy(private)
    path.write_text("".join(line for line in path.read_text().splitlines(True) if "cost-state" not in line))
    refroze(private)
    got = scored(tmp_path, private, frozen(tmp_path, private))
    assert got["verdict"] == "FAIL" and "not-checked" in [row["result"] for row in got["rows"]]


def test_an_error_while_judging_gives_fail(tmp_path, monkeypatch):
    private = walked(tmp_path)
    record = frozen(tmp_path, private)

    def boom(path):
        raise OSError(b.MARKER)

    monkeypatch.setattr(verdict.recorderrule, "judge", boom)
    got = scored(tmp_path, private, record)
    assert got["verdict"] == "FAIL" and got["rows"][0]["error"] == "OSError"
    assert b.MARKER not in (tmp_path / "verdict.md").read_text()


def test_a_hash_that_differs_after_scoring_gives_fail(tmp_path, monkeypatch):
    private = walked(tmp_path)
    record = frozen(tmp_path, private)
    real = verdict.recorderrule.judge

    def and_change(path):
        (tmp_path / "rules.md").write_text("another\n")
        return real(path)

    monkeypatch.setattr(verdict.recorderrule, "judge", and_change)
    got = scored(tmp_path, private, record)
    assert got["verdict"] == "FAIL" and got["hashes_still_match"] is False


def test_a_verdict_path_that_cannot_be_written_spends_nothing(tmp_path):
    private = walked(tmp_path)
    record = frozen(tmp_path, private)
    with pytest.raises(verdict.Refused):
        verdict.score(private, record, tmp_path / "no-such-folder" / "verdict.md")
    assert not verdict.marker().exists()


@pytest.mark.parametrize("gone", ["walk.json", "rules.md", "copy"])
def test_a_file_removed_while_judging_gives_a_written_fail(tmp_path, monkeypatch, gone):
    private = walked(tmp_path)
    record = frozen(tmp_path, private)
    real = verdict.recorderrule.judge
    target = {"walk.json": private / "walk.json", "rules.md": tmp_path / "rules.md", "copy": a_copy(private)}[gone]

    def and_remove(path):
        got = real(path)
        if Path(path).stem == "s1":  # the last session judged, so every one was read first
            target.unlink()
        return got

    monkeypatch.setattr(verdict.recorderrule, "judge", and_remove)
    got = scored(tmp_path, private, record)
    assert got["verdict"] == "FAIL" and got["hashes_still_match"] is False


def test_a_walk_with_no_session_is_refused(tmp_path):
    private = walked(tmp_path)
    walk = json.loads((private / "walk.json").read_text())
    walk["accepted"][0]["sessions"] = []
    (private / "walk.json").write_text(json.dumps(walk))
    with pytest.raises(verdict.Refused):
        frozen(tmp_path, private)


def test_fewer_than_twelve_is_refused(tmp_path):
    made.make(tmp_path, 1)
    private = tmp_path / "private"
    eligibility.walk(tmp_path / "done", tmp_path / "projects", private)
    with pytest.raises(verdict.Refused):
        frozen(tmp_path, private)


@pytest.mark.parametrize("change", ["named", "copy", "walk", "added", "removed"])
def test_a_changed_added_or_removed_file_is_refused(tmp_path, change):
    private = walked(tmp_path)
    record = frozen(tmp_path, private)
    if change == "named":
        (tmp_path / "rules.md").write_text("another\n")
    elif change == "copy":
        a_copy(private).write_text("{}\n")
    elif change == "walk":
        (private / "walk.json").write_text((private / "walk.json").read_text() + " ")
    elif change == "added":
        (a_copy(private).parent / "extra.jsonl").write_text("{}\n")
    else:
        a_copy(private).unlink()
    with pytest.raises(verdict.Refused):
        verdict.score(private, record, tmp_path / "verdict.md")
    assert not (tmp_path / "verdict.md").exists() and not verdict.marker().exists()


def test_a_second_score_or_freeze_is_refused_whatever_the_folders(tmp_path):
    private = walked(tmp_path)
    record = frozen(tmp_path, private)
    other = tmp_path / "other"
    shutil.copytree(private, other)
    second = tmp_path / "freeze-2.md"
    verdict.freeze(other, second, [])
    scored(tmp_path, private, record)
    with pytest.raises(verdict.Refused):
        verdict.score(other, second, tmp_path / "verdict-2.md")
    with pytest.raises(verdict.Refused):
        verdict.freeze(other, tmp_path / "freeze-3.md", [])


def test_a_score_after_a_crash_is_refused(tmp_path, monkeypatch):
    private = walked(tmp_path)
    record = frozen(tmp_path, private)

    def crash(path):
        raise KeyboardInterrupt

    monkeypatch.setattr(verdict.recorderrule, "judge", crash)
    with pytest.raises(KeyboardInterrupt):
        verdict.score(private, record, tmp_path / "verdict.md")
    monkeypatch.undo()
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    with pytest.raises(verdict.Refused):
        verdict.score(private, record, tmp_path / "verdict.md")


def test_the_command_runs_both_steps(tmp_path, capsys):
    private = walked(tmp_path)
    record, out = tmp_path / "freeze.md", tmp_path / "verdict.md"
    assert verdict.main(["freeze", str(private), str(record), str(tmp_path / "done" / made.name(1) / "progress.md")]) == 0
    assert verdict.main(["score", str(private), str(record), str(out)]) == 0
    assert "PASS" in capsys.readouterr().out
    assert verdict.main(["score", str(private), str(record), str(out)]) == 2
