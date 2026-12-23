"""The saved trial manifests ``tests/ci_support/trials/S-01.txt`` to ``S-10.txt`` (issue 1420)."""

from __future__ import annotations

import re

import pytest

SERIAL = "tests/cli/test_verify_sync_hooks.py"
GUARD = "tests/hooks/test_launch_level_guard.py"
GUARD_SPEED = "tests/hooks/test_launch_level_guard_speed.py"
SPEED = re.compile(r"::test_speed_[A-Za-z0-9_]*(\[|$)")


@pytest.fixture(scope="module")
def manifests(cli):
    return {
        path.stem: cli.read_manifest(path)
        for path in sorted(cli.TRIALS_DIR.glob("S-??.txt"))
    }


def test_ten_manifests_are_saved_and_the_trials_check_passes(cli, capsys):
    assert sorted(cli.REQUIRED_STRATEGIES) == [f"S-{n:02d}" for n in range(1, 11)]
    assert cli.main(["trials"]) == 0
    out = capsys.readouterr().out
    assert "trials: 10 manifest(s)" in out
    assert "trials: ok" in out


def test_no_manifest_is_marked_incomplete(manifests):
    assert {name for name, (_, incomplete) in manifests.items() if incomplete} == set()


def test_the_remainder_sets_of_s01_and_s02_are_eight_files_each_and_disjoint_from_every_other_manifest(
    cli, manifests
):
    batch = {
        "S-01": "tests/skills/test_closeout_protocol.py",
        "S-02": "tests/unit/test_ccsession_tag.py",
    }
    inventory = set(cli.inventory()[0])
    remainder: dict[str, set[str]] = {}
    for name, first in batch.items():
        entries = manifests[name][0]
        assert entries[0] == first
        assert len(entries) == 9 and len(set(entries)) == 9
        assert set(entries) <= inventory
        remainder[name] = set(entries[1:])
    assert not remainder["S-01"] & remainder["S-02"]
    assert not (remainder["S-01"] | remainder["S-02"]) & set(batch.values())
    for name, (entries, _) in manifests.items():
        if name in batch:
            continue
        for entry in entries:
            named = entry.split("::", 1)[0].rstrip("/")
            for mine in remainder.values():
                assert not any(
                    path == named or path.startswith(named + "/") for path in mine
                ), f"{name} names {entry}, which a remainder set holds"


def test_s03_holds_the_four_large_command_cases_and_none_is_in_s04(manifests):
    s03, s04 = manifests["S-03"][0], manifests["S-04"][0]
    assert len(s03) == 4
    assert all(
        item.startswith(f"{GUARD_SPEED}::test_speed_large_commands[") for item in s03
    )
    assert not set(s03) & set(s04)


def test_s04_holds_no_speed_timer_caller_and_every_id_of_the_guard_file_otherwise(
    manifests,
):
    s04 = manifests["S-04"][0]
    assert s04
    assert all(item.startswith(f"{GUARD}::") for item in s04)
    assert not [item for item in s04 if SPEED.search(item)]
    assert any(" " in item for item in s04)  # ids with spaces stay whole


def test_no_manifest_names_the_serial_file(manifests):
    assert not [
        name
        for name, (entries, _) in manifests.items()
        if any(SERIAL in entry for entry in entries)
    ]
