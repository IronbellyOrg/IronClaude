"""The saved trial manifests ``tests/ci_support/trials/S-01.txt`` to ``S-10.txt`` (issue 1420)."""

from __future__ import annotations

import re

import pytest

SERIAL = "tests/cli/test_verify_sync_hooks.py"
GUARD = "tests/hooks/test_launch_level_guard.py"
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


def test_only_the_first_two_manifests_wait_for_a_remainder_set(manifests):
    assert {name for name, (_, incomplete) in manifests.items() if incomplete} == {
        "S-01",
        "S-02",
    }


def test_s03_holds_the_four_large_command_cases_and_none_is_in_s04(manifests):
    s03, s04 = manifests["S-03"][0], manifests["S-04"][0]
    assert len(s03) == 4
    assert all(item.startswith(f"{GUARD}::test_speed_large_commands[") for item in s03)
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
