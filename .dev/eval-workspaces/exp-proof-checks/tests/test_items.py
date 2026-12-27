"""What the readers are shown, and the saved history, with `gh` and `git` replaced."""

import json
import subprocess

import common
import items
import pytest
import readers

ROWS = [{"case": "a", "flags": [{"id": "t.py:looser", "where": "tests/t.py"}]},
        {"case": "b", "flags": [{"id": "t.py:looser", "where": "tests/t.py"}]}]


def test_items_have_unique_ids_name_no_check_and_keep_missing_history_out(monkeypatch):
    monkeypatch.setattr(items, "_git", lambda repo, *args: "x" * 30_000)
    made = items.locations("weaker_tests", ROWS, {"a": {"description": "title", "history": "a review"}})
    assert [i["id"] for i in made] == ["a:t.py:looser", "b:t.py:looser"]
    assert [i["history"] for i in made] == ["a review", None]
    assert made[0]["shown"].endswith("[cut]") and len(made[0]["shown"]) < 20_100
    assert all("weaker_tests" not in json.dumps(i) and i["control"] is None for i in made)


def test_a_hook_item_shows_the_command_and_the_message():
    row = {"case": "h@1", "flags": [{"id": "h:newly_refused:1", "command": "ls", "message": "BLOCKED"}]}
    [made] = items.locations("hook_replay", [row], {})
    assert made["shown"] == "command: ls\nrefusal message: BLOCKED"


@pytest.mark.parametrize("check", ["weaker_tests", "hook_replay"])
def test_the_known_items_fill_a_packet(check):
    rule = {"readers": {"flags_per_packet": 6, "controls_per_packet": 2}}
    known = items.controls(check, common.ROOT)
    assert readers.packets(check, items.locations("hook_replay", [], {}) + [{**known[0], "control": None}],
                           known, rule)


def fake_gh(fail=False):
    def run(command, **kwargs):
        if command[0] == "git":
            return subprocess.CompletedProcess(command, 0, "Merge pull request #7 from x\n", "")
        if fail and command[1] == "api":
            raise subprocess.CalledProcessError(1, command)
        early, late = "2026-12-01T00:00:00Z", "2026-12-09T00:00:00Z"
        if command[1] == "api":
            out = [{"body": "line early", "created_at": early}, {"body": "line late", "created_at": late}]
        else:
            out = {"title": "Title", "body": "Body", "mergedAt": "2026-12-05T00:00:00Z",
                   "commits": [{"messageHeadline": "commit early", "messageBody": "", "committedDate": early}],
                   "reviews": [{"body": "review late", "submittedAt": late}],
                   "comments": [{"body": "comment early", "createdAt": early}]}
        return subprocess.CompletedProcess(command, 0, json.dumps(out), "")
    return run


@pytest.mark.parametrize("subject, number, form", [
    ("Merge pull request #7 from x", "7", "merge"),
    ("feat: a thing (#441) (#469)", "469", "squash"),
    ("fix (#12) without a number at the end", None, None),
])
def test_a_case_finds_its_pull_request_from_either_subject_form(subject, number, form):
    assert items.pull_request(subject) == (number, form)


def test_history_keeps_only_text_from_before_the_merge(tmp_path, monkeypatch):
    (tmp_path / "weaker_tests").mkdir()
    (tmp_path / "weaker_tests" / "cases.json").write_text('{"scored": ["a"]}')
    target = tmp_path / "weaker_tests" / "private" / "history.json"
    monkeypatch.setattr(items.subprocess, "run", fake_gh(fail=True))
    with pytest.raises(ValueError):
        items.history("weaker_tests", tmp_path)
    assert not target.exists()
    monkeypatch.setattr(items.subprocess, "run", fake_gh())
    items.history("weaker_tests", tmp_path)
    saved = json.loads(target.read_text())["a"]
    assert saved["description"] == "Title\n\nBody"
    assert all(text in saved["history"] for text in ("Title", "commit early", "comment early", "line early"))
    assert "late" not in saved["history"]
