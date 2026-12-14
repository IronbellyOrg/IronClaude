"""The lock and atomic-write helpers live in ``engine.state``; the old paths give the same objects (issue 1210)."""

from __future__ import annotations

import inspect

import pytest

from superclaude.cli.asks import commands, relay
from superclaude.cli.engine import state
from superclaude.cli.sweep import ledger


def test_there_is_exactly_one_lock_timeout_class():
    assert (
        relay.LockTimeout
        is commands.LockTimeout
        is ledger.LockTimeout
        is state.LockTimeout
    )


def test_the_old_import_paths_are_the_same_objects():
    assert ledger.write_atomic is state.write_atomic
    assert ledger.LOCK_TIMEOUT_SECONDS is state.LOCK_TIMEOUT_SECONDS


def test_the_default_wait_is_10_seconds_for_both_locked_functions():
    assert state.LOCK_TIMEOUT_SECONDS == 10
    for fn in (state.locked, ledger.locked):
        default = inspect.signature(fn).parameters["timeout"].default
        assert default == state.LOCK_TIMEOUT_SECONDS == 10, fn


def test_state_locked_needs_a_lock_name_and_the_ledger_wrapper_defaults_its_own():
    assert inspect.signature(state.locked).parameters["lock_name"].default is (
        inspect.Parameter.empty
    )
    assert (
        inspect.signature(ledger.locked).parameters["lock_name"].default
        == ledger.LOCK_NAME
        == "run-ledger.lock"
    )


def test_the_ledger_wrapper_takes_the_ledger_lock(tmp_path):
    target = tmp_path / "ledger.json"
    with ledger.locked(target):
        assert (tmp_path / "run-ledger.lock").exists()
    with ledger.locked(target, lock_name="asks.lock"):
        assert (tmp_path / "asks.lock").exists()


def test_a_held_lock_times_out_with_the_one_class(tmp_path):
    target = tmp_path / "ledger.json"
    with state.locked(target, "x.lock"):
        with pytest.raises(state.LockTimeout):
            with ledger.locked(target, timeout=0.1, lock_name="x.lock"):
                pass
