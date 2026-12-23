"""The T-SPD-5 large-command speed cases of the launch-level guard tests.

Their own file so that the CI planner gives them their own test group (issue 1420): beside the
rest of test_launch_level_guard.py they piled up on two of its four processes. The helpers and
limits stay in that file.
"""

from __future__ import annotations

import json

import pytest

from tests.hooks.test_launch_level_guard import (
    HOOK,
    LARGE_COMMANDS,
    LARGE_LIMIT_S,
    LARGE_RUNS,
    _bash,
    _bind,
    _spd_env,
    _spd_row,
    _spd_time,
    speed_report,  # noqa: F401
)


@pytest.mark.parametrize("name", list(LARGE_COMMANDS))
def test_speed_large_commands(tmp_path, speed_report, name):  # noqa: F811
    # T-SPD-5: governed full-submit session, each run under LARGE_LIMIT_S
    # (3.5 s, asserted; 1 s design target reported).
    env = _spd_env(tmp_path, tmp_path / "home")
    _bind(tmp_path, "full-submit")
    stdin = json.dumps(_bash(LARGE_COMMANDS[name])).encode()
    times, codes = _spd_time(HOOK, stdin, env, LARGE_RUNS)
    if name == "1MB-big":
        assert codes == {2}  # LL-BIG at once
    worst = max(times)
    verdict = "PASS" if worst < LARGE_LIMIT_S else "FAIL"
    if worst >= 1.0:
        verdict += " (over 1 s design target)"
    _spd_row(
        f"T-SPD-5 guard, governed FS, {name}",
        LARGE_RUNS,
        times,
        f"every run under {LARGE_LIMIT_S:g} s (asserted; design target 1 s, reported)",
        f"{verdict}: max {worst * 1000:.1f} ms",
        note=f"exit {sorted(codes)}",
    )
    assert worst < LARGE_LIMIT_S, (
        f"T-SPD-5 {name}: slowest run {worst:.3f} s, limit {LARGE_LIMIT_S:g} s"
    )
