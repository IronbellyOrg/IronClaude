"""The paged read of ``orchestration run-list`` and its allow rule (issue 1735)."""

from __future__ import annotations

import json

import pytest

from superclaude.cli.engine import orca
from superclaude.cli.engine.allowlist import RUN_LIST, ArgvRejected, check
from superclaude.cli.sweep import probes

FIRST = ["orchestration", "run-list", "--json", "--limit", "100"]


def page(runs, **result) -> str:
    return json.dumps({"ok": True, "result": {"runs": runs, **result}})


def row(n: int) -> dict:
    return {"id": f"run_{n:012x}", "objective": f"run {n}"}


def scripted(*replies):
    """A runner that answers ``replies`` in order; ``calls`` holds the argv."""
    calls: list[list[str]] = []

    def runner(argv):
        calls.append(list(argv))
        reply = replies[len(calls) - 1]
        return reply if isinstance(reply, tuple) else (0, reply)

    return runner, calls


@pytest.mark.parametrize("last", [{}, {"nextCursor": None}, {"nextCursor": ""}])
def test_one_page_ends_on_an_absent_null_or_empty_cursor(last):
    runner, calls = scripted(page([row(1)], **last))

    assert orca.read_run_list(runner) == [row(1)]
    assert calls == [FIRST]


def test_two_pages_are_joined_and_the_second_call_carries_the_cursor():
    runner, calls = scripted(page([row(1)], nextCursor="c1"), page([row(2)]))

    assert orca.read_run_list(runner) == [row(1), row(2)]
    assert calls == [FIRST, [*FIRST, "--cursor", "c1"]]
    for argv in calls:
        check(RUN_LIST, argv)


def test_a_run_seen_on_an_earlier_page_is_listed_once():
    runner, _ = scripted(page([row(1)], nextCursor="c1"), page([row(1), row(2)]))

    assert orca.read_run_list(runner) == [row(1), row(2)]


BAD = [
    ((1, page([])), "exited 1"),
    ("not json", "did not return JSON"),
    (json.dumps({"ok": False}), "did not return ok=true"),
    (json.dumps({"ok": True, "result": {}}), "no runs list"),
    (page([], nextCursor=7), "unusable cursor"),
    (page([], nextCursor="-x"), "unusable cursor"),
]


@pytest.mark.parametrize("bad,cause", BAD)
@pytest.mark.parametrize("before", [(), (page([row(1)], nextCursor="c1"),)])
def test_a_page_that_cannot_be_read_fails_the_whole_read(before, bad, cause):
    runner, _ = scripted(*before, bad)

    with pytest.raises(orca.RunListError, match=cause):
        orca.read_run_list(runner)


def test_a_repeated_cursor_fails_the_read():
    runner, _ = scripted(page([], nextCursor="c1"), page([], nextCursor="c1"))

    with pytest.raises(orca.RunListError, match="repeated"):
        orca.read_run_list(runner)


def test_the_page_bound_fails_the_read():
    runner, calls = scripted(
        *[page([], nextCursor=f"c{n}") for n in range(orca.MAX_RUN_PAGES)]
    )

    with pytest.raises(orca.RunListError, match="more than"):
        orca.read_run_list(runner)
    assert len(calls) == orca.MAX_RUN_PAGES


def test_ready_is_asked_only_before_a_later_page():
    runner, calls = scripted(page([row(1)]))
    assert orca.read_run_list(runner, ready=lambda: False) == [row(1)]

    runner, calls = scripted(page([row(1)], nextCursor="c1"))
    with pytest.raises(orca.RunListError, match=orca.NO_TIME):
        orca.read_run_list(runner, ready=lambda: False)
    assert calls == [FIRST]


@pytest.mark.parametrize(
    "argv",
    [
        ["orchestration", "run-list", "--json"],
        ["orchestration", "run-list", "--json", "--limit", "200"],
        [*FIRST, "--x"],
        [*FIRST, "--cursor", "-x"],
        [*FIRST, "--cursor", "c1", "--include-remote"],
    ],
)
def test_the_allow_rule_refuses_every_other_form(argv):
    with pytest.raises(ArgvRejected):
        check(RUN_LIST, argv)


def test_the_cursor_pattern_is_the_sweeps():
    assert orca.RUN_CURSOR_RE == probes.CURSOR_RE
