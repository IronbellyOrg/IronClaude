"""The collection order that keeps the four long speed cases on four processes (issue 1420)."""

from __future__ import annotations

from types import SimpleNamespace

from tests.conftest import spread_speed_cases

SPEED = "test_launch_level_guard_speed.py"


def _items(files):
    return [
        SimpleNamespace(path=SimpleNamespace(name=name), n=n)
        for n, name in enumerate(files)
    ]


def test_each_quarter_of_the_run_starts_with_one_speed_case():
    items = _items(["a.py"] * 50 + [SPEED] * 4 + ["z.py"] * 46)
    before = sorted(item.n for item in items)
    spread_speed_cases(items)
    assert [i for i, item in enumerate(items) if item.path.name == SPEED] == [
        0,
        25,
        50,
        75,
    ]
    assert sorted(item.n for item in items) == before  # nothing lost or doubled


def test_a_run_without_the_speed_cases_keeps_its_order():
    items = _items(["b.py", "a.py"])
    spread_speed_cases(items)
    assert [item.n for item in items] == [0, 1]
