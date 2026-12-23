"""The Decide request builder and its no-draft refusals (issue 1623, Task 4). Invented text only."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import pytest

from superclaude.cli.asks import decision_decide as dd
from superclaude.cli.review.decide import contract
from superclaude.cli.sweep import ask_format

pytestmark = pytest.mark.usefixtures("every_depth")

ASK = "ask1:A:rec:a#0"


def fields(**over) -> dict:
    base = {
        "question": "Which store should hold the cache?",
        "options": [
            {"label": "memory", "effect": "fast, lost on restart"},
            {"label": "disk", "effect": "slower, kept"},
            {"label": "both", "effect": ""},
        ],
        "recommend": {
            "label": "disk",
            "authority": "Zebra authority",
            "reason": "quokka reason",
        },
        "context": "The cache is read on every request.",
        "risk": "none",
        "evidence": ["docs/cache.md:3", "src/cache.py:10"],
        "prior_answer": None,
        "multi_select": False,
        "quality": [],
    }
    base.update(over)
    return base


def classified(**over) -> dict:
    return {
        "event": "classified",
        "ask_id": ASK,
        "category": "open-decision",
        "complexity": "standard",
        "taxonomy_version": "ask-format/1",
        "fields": fields(**over),
    }


def row(**over) -> dict:
    base = {
        "ask_id": ASK,
        "status": "open",
        "kind": "dispatch",
        "dispatch": "ctx_aaaa",
        "worktree": "issue-989",
        "question": "Which store should hold the cache?",
    }
    base.update(over)
    return base


def test_a_request_built_from_a_stored_ask_passes_the_decide_contract():
    request = dd.build_request(
        row(),
        classified(),
        run_id="20261222T120000Z-a1b2",
        output_dir="/tmp/decide/run",
    )
    assert contract.validate_request(request) == []
    assert request["schema"] == "decide-request/1" == contract.SCHEMAS["request"]
    assert request["repo"] == "IronbellyOrg/IronClaude"
    assert request["config"] == "standard"
    assert request["origin"] == {
        "kind": "ask-ledger",
        "ask_id": ASK,
        "labels": ["memory", "disk", "both"],
    }
    (decision,) = request["decisions"]
    assert decision["question"] == classified()["fields"]["question"]
    assert [o["id"] for o in decision["options"]] == ["o1", "o2", "o3"]
    assert [o["text"] for o in decision["options"]] == [
        "memory: fast, lost on restart",
        "disk: slower, kept",
        "both",  # no effect: just the label
    ]
    assert decision["title"] == decision["question"][:80]
    assert decision["context"] == (
        "Context: The cache is read on every request.\n"
        "Risk: none\n"
        "Evidence: docs/cache.md:3; src/cache.py:10"
    )


def test_a_request_names_the_workers_checkout_in_its_origin_and_stays_valid():
    # Decide reads source files inside the checkout it is told to use: the worker's, not the
    # coordinator's, because the worker's question may cite a file that is not merged yet
    request = dd.build_request(
        row(),
        classified(),
        run_id="r",
        output_dir="/tmp/decide/r",
        worktree="/work/issue-989",
    )
    assert request["origin"]["worktree"] == "/work/issue-989"
    assert contract.validate_request(request) == []
    plain = dd.build_request(row(), classified(), run_id="r", output_dir="/tmp/x")
    assert "worktree" not in plain["origin"]


def test_the_request_never_carries_the_askers_recommendation_or_a_forbidden_key():
    request = dd.build_request(row(), classified(), run_id="r", output_dir="/tmp/x")
    text = json.dumps(request)
    assert "Zebra authority" not in text and "quokka reason" not in text
    assert "Recommend" not in text
    for key in contract.FORBIDDEN_FIELDS:
        assert key not in request
        assert key not in request["decisions"][0]
    # the recommended label is still an option label, so the word may appear there
    assert "disk" in text


def test_a_long_question_is_cut_to_80_characters_in_the_title_only():
    long = "Why " * 60
    request = dd.build_request(
        row(), classified(question=long), run_id="r", output_dir="/tmp/x"
    )
    (decision,) = request["decisions"]
    assert len(decision["title"]) == 80 and decision["question"] == long


def test_the_run_id_is_the_utc_stamp_and_the_ledger_code():
    now = datetime(2026, 12, 22, 9, 5, 7, tzinfo=timezone.utc)
    assert dd.make_run_id(now, "k4m2", "deep") == "20261222T090507Z-k4m2-deep"


# ------------------------------------------------------------------ the refusals


def decided(**over) -> dict:
    base = {
        "event": "decided",
        "ask_id": ASK,
        "pipeline": "standard",
        "config": "v0",
        "attempt": "x",
    }
    base.update(over)
    return base


def test_a_valid_ask_has_no_refusal():
    assert dd.build_refusal(row(), classified(), []) is None


@pytest.mark.parametrize(
    ("token", "args"),
    [
        ("unmatched", (None, classified(), [])),
        ("not_open", (row(status="answered"), classified(), [])),
        ("not_open", (row(status="withdrawn"), classified(), [])),
        ("already_decided", (row(), classified(), [decided()])),
        ("no_category", (row(), None, [])),  # the backlog guard
        ("no_category", (row(), {**classified(), "category": "bogus"}, [])),
        ("bad_quality", (row(), classified(quality=["T5"]), [])),
        ("bad_quality", (row(), classified(quality=["unparsed"]), [])),
        ("multi_question", (row(), classified(multi_select=True), [])),
        ("multi_question", (row(), classified(quality=["multi_question"]), [])),
        (
            "fewer_than_two_options",
            (row(), classified(options=[{"label": "only", "effect": "x"}]), []),
        ),
        ("no_worktree", (row(worktree=None), classified(), [])),
        ("no_worktree", (row(worktree=""), classified(), [])),
        (
            "no_worktree",
            ({k: v for k, v in row().items() if k != "worktree"}, classified(), []),
        ),
    ],
)
def test_one_refusal_per_token(token, args):
    assert dd.build_refusal(*args) == token


def test_every_hard_fail_quality_id_and_unparsed_refuses_and_a_soft_one_does_not():
    for hard in ask_format._HARD | {"unparsed"}:
        assert dd.build_refusal(row(), classified(quality=[hard]), []) == "bad_quality"
    for soft in ("W1", "W4", "W5", "legacy_marker"):
        assert dd.build_refusal(row(), classified(quality=[soft]), []) is None


def test_the_refusals_are_tried_in_the_documented_order():
    both = classified(quality=["T1"], multi_select=True, options=[])
    assert dd.build_refusal(None, both, [decided()]) == "unmatched"
    assert dd.build_refusal(row(status="answered"), both, [decided()]) == "not_open"
    assert dd.build_refusal(row(), both, [decided()]) == "already_decided"
    assert dd.build_refusal(row(), both, []) == "bad_quality"
    # the worktree checks come last: a question that cannot go to Decide at all is refused first
    few = classified(options=[])
    assert dd.build_refusal(row(worktree=None), few, []) == "fewer_than_two_options"
    assert dd.BUILD_REFUSALS == (
        "unmatched",
        "not_open",
        "already_decided",
        "no_category",
        "bad_quality",
        "multi_question",
        "fewer_than_two_options",
        "no_worktree",
        "worktree_gone",  # decided by the command: it needs the list of checkouts
    )


def test_the_module_imports_nothing_from_the_review_package():
    source = Path(dd.__file__).read_text(encoding="utf-8")
    assert "superclaude.cli.review" not in source
