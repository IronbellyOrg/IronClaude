"""The shadow step of the coordinator's Wave 5 (issue 917, `refs/watch.md`).

Static text checks: each pinned sentence is one rule, and the check fails when it is removed.
"""

from __future__ import annotations

import pytest

from tests.skills.test_coordinator_protocol import SKILL_DIR

WATCH = SKILL_DIR / "refs" / "watch.md"

# name -> the exact words that carry the rule
PINNED = {
    "the switch": "First run `superclaude asks decide shadow-status`. On `off` skip this section.",
    "never delayed": (
        "The person's answer goes to the worker at once and is never delayed by the trial."
    ),
    "after the relay is shown": "After the relay has been shown to the person, run",
    "the class F pair rule": "Classes F, P, D and H: start the two decision runs of the pair",
    "the pair replaces the normal run": (
        "The pair replaces the ask's normal Decide run, whose depth is one of the two, and no "
        "third run is built"
    ),
    "never live": "then `route` without `--live`",
    "the N-only row rule": (
        "Class N, and a fact ask that `build` refuses with `fewer_than_two_options`: start no "
        "run; the row is written with empty runs."
    ),
    "held until answered": "The results are held until the person has answered.",
    "never relayed": (
        "they are never relayed to the worker and never shown to the person as an answer"
    ),
    "nothing shown before the answer": (
        "Until the person has answered, show no pick and no rationale, even on `escalate`."
    ),
    "the person is told a draft is held back": (
        "tell the person in one line that a Decide draft exists and is held back until they "
        "answer"
    ),
    "the draft follows the answer": (
        "Right after the person's answer and after `shadow-map` (so the draft cannot change "
        "the mapping), show the draft itself"
    ),
    "the mapping rule": (
        "use `other` when the words name no option or are unclear, so the human column is "
        "filled one way."
    ),
    "give up times out first": (
        "when you give up on a pair member that has a run folder but no `decided` line, first "
        "run `superclaude asks decide route <ask id> --run-dir <folder> --timed-out`"
    ),
    "record after": "Only then run `superclaude asks decide shadow-record",
    "record only when complete": (
        "only when every pair member has a `decided` line or you have decided to give up on a "
        "member that was never built (then with `--give-up`)"
    ),
    "the worker's pull request carries it": (
        "The worker's normal commit and pull request carry the file."
    ),
}


def check(text: str) -> None:
    for name, words in PINNED.items():
        assert words in text, f"refs/watch.md lacks: {name}"


def test_watch_carries_the_shadow_step():
    check(WATCH.read_text(encoding="utf-8"))


@pytest.mark.parametrize("name", sorted(PINNED))
def test_removing_one_rule_fails_the_check(name):
    text = WATCH.read_text(encoding="utf-8")
    assert text.count(PINNED[name]) == 1
    with pytest.raises(AssertionError, match="refs/watch.md lacks"):
        check(text.replace(PINNED[name], "", 1))


def test_the_timed_out_route_comes_before_the_record():
    text = WATCH.read_text(encoding="utf-8")
    assert text.index(PINNED["give up times out first"]) < text.index(
        PINNED["record after"]
    )
