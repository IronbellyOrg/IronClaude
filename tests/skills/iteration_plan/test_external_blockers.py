"""A blocker in a repository the team file does not list is named `<owner>/<name>#<number>`: sorting, the live projection and the owner-facing text must take it."""

from types import SimpleNamespace

import pytest
from lib import keys as keymod  # noqa: E402
from lib import live, planrecord, workmap  # noqa: E402

EXTERNAL = "other-org/lib#7"


def test_display_keys_sort_before_external_identities_and_each_group_in_order():
    items = [
        EXTERNAL,
        "WEB-10",
        "other-org/lib#12",
        "WEB-9",
        "DOCS-3",
        "another-org/x#1",
    ]
    assert sorted(items, key=keymod.sort_key) == [
        "DOCS-3",
        "WEB-9",
        "WEB-10",
        "another-org/x#1",
        EXTERNAL,
        "other-org/lib#12",
    ]


@pytest.mark.parametrize(
    "bad", ["", "7", "WEB-0", "web-1", "owner/name", "owner/name#0"]
)
def test_a_text_that_is_neither_a_key_nor_an_external_identity_is_refused(bad):
    with pytest.raises(keymod.KeysError):
        keymod.sort_key(bad)


def test_the_live_projection_takes_an_external_open_blocker():
    blocked = [
        {"key": "WEB-13", "blocker": EXTERNAL, "blocker_state": "open"},
        {"key": "WEB-13", "blocker": "WEB-9", "blocker_state": "open"},
    ]
    rows = live.projection(
        ["WEB-13"],
        {"WEB-13": {"assignees": "", "milestone": ""}},
        {},
        blocked,
        {},
        set(),
    )
    assert (
        rows[0]["open_blockers"] == f"WEB-9,{EXTERNAL}"
        and rows[0]["blocker_read"] == "ok"
    )


def test_an_external_blocker_is_named_in_full_in_the_owner_facing_text():
    inp = SimpleNamespace(
        keys={}, cfg={"repositories": [{"key": "WEB", "repo": "sample-org/web"}]}
    )
    assert workmap.ref(inp, EXTERNAL) == "other-org/lib #7 (not read in this run)"
    text = planrecord.finish(inp, "waits " + planrecord.mark(EXTERNAL) + " first")
    assert (
        "other-org/lib #7 (not read in this run)" in text
        and planrecord.LEFT not in text
        and planrecord.RIGHT not in text
    )
