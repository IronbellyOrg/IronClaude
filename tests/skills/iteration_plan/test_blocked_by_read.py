"""The blocked-by read (wave 1): every page, the repository of a blocker from `repository_url`; and the privacy of what a run writes (files 0600, folders 0700)."""

import json
import os
import stat
from datetime import datetime, timezone

import iterplan  # noqa: E402
import pytest
from lib import snapshot, state  # noqa: E402

from .conftest import FakeGh, ok

PAGE_ONE = [{"number": n, "state": "open"} for n in range(1, 31)]
PAGE_TWO = [{"number": 31, "state": "closed"}, {"number": 32, "state": "open"}]


def make(team_config, fake):
    from lib import gh

    return gh.Gh(team_config, transport=fake, sleep=lambda s: None)


def test_every_page_of_the_blockers_is_read_and_a_failed_read_is_still_unknown(
    team_config,
):
    fake = FakeGh().on("dependencies/blocked_by", ok(json.dumps([PAGE_ONE, PAGE_TWO])))
    got = snapshot.read_blocked_by(make(team_config, fake), "sample-org/web", 5)
    assert [b["number"] for b in got] == list(range(1, 33))
    (call,) = fake.calls
    assert "--paginate" in call and "--slurp" in call
    assert call[-1].endswith("/dependencies/blocked_by?per_page=100")
    refused = FakeGh().on("dependencies/blocked_by", ok("{}"))
    assert (
        snapshot.read_blocked_by(make(team_config, refused), "sample-org/web", 5)
        is None
    )


@pytest.mark.parametrize(
    "blocker,expected",
    [
        (
            {
                "number": 7,
                "repository_url": "https://api.github.com/repos/Other-Org/Lib",
            },
            "other-org/lib",
        ),
        (
            {
                "number": 7,
                "repository_url": "https://api.github.com/repos/other-org/lib/",
            },
            "other-org/lib",
        ),
        (
            {"number": 7, "repository": {"full_name": "Third-Org/Tool"}},
            "third-org/tool",
        ),
        ({"number": 7}, "sample-org/web"),
        (
            {
                "number": 7,
                "repository_url": "garbage",
                "repository": {"full_name": "a/b"},
            },
            "a/b",
        ),
    ],
)
def test_the_repository_of_a_blocker_comes_from_the_rest_url_first(blocker, expected):
    assert snapshot.blocker_repo(blocker, "sample-org/web") == expected


def test_a_run_folder_and_its_files_are_closed_to_other_local_users(tmp_path):
    old = os.umask(0o022)
    try:
        run = state.create_run(
            tmp_path / "runs",
            "Iteration 4",
            datetime(2026, 12, 1, tzinfo=timezone.utc),
            "s1",
        )
        assert (
            stat.S_IMODE(run.path.stat().st_mode) == 0o700
        )  # whatever the caller's umask and the mode of the root
        assert stat.S_IMODE((tmp_path / "runs").stat().st_mode) == 0o700
    finally:
        os.umask(old)


def test_a_run_folder_made_by_an_earlier_build_is_closed_when_it_is_reopened(tmp_path):
    old = os.umask(0o022)
    try:
        run = state.create_run(
            tmp_path / "runs",
            "Iteration 4",
            datetime(2026, 12, 1, tzinfo=timezone.utc),
            "s1",
        )
        (run.path / "cards").mkdir()
        loose = run.path / "cards" / "batch-01.md"
        loose.write_text("issue text", encoding="utf-8")
        script = run.path / "tmp" / "run.sh"
        script.write_text("#!/bin/sh\n", encoding="utf-8")
        for path, mode in (
            (loose, 0o644),
            (script, 0o755),
            (run.path / "cards", 0o755),
            (run.path, 0o755),
        ):
            os.chmod(path, mode)
        outside = tmp_path / "outside.txt"
        outside.write_text("not in the run", encoding="utf-8")
        os.chmod(outside, 0o644)
        (run.path / "link").symlink_to(outside)
        state.open_run(run.path)
        modes = {
            p.name: stat.S_IMODE(p.stat().st_mode)
            for p in (run.path, run.path / "cards", loose, script)
        }
        assert modes == {
            run.path.name: 0o700,
            "cards": 0o700,
            "batch-01.md": 0o600,
            "run.sh": 0o700,
        }  # no group or other bit left; the owner's execute bit stays
        assert stat.S_IMODE(outside.stat().st_mode) == 0o644  # a link is never followed
    finally:
        os.umask(old)


def test_the_driver_runs_every_verb_under_a_private_umask_and_puts_the_callers_back(
    monkeypatch,
):
    seen = {}

    def spy(argv=None):
        previous = os.umask(0o077)
        seen["inside"] = (
            previous  # the umask this verb ran under was the one main set: reading it sets it back
        )
        os.umask(previous)
        return 0

    monkeypatch.setattr(iterplan, "_main", spy)
    old = os.umask(0o022)
    try:
        assert iterplan.main(["status"]) == 0
        assert seen["inside"] == 0o077
        assert os.umask(0o022) == 0o022
    finally:
        os.umask(old)
