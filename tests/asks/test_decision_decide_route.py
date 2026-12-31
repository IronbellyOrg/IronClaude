"""The routing function of the written escalation rule (issue 1623, Task 5). Invented text only."""

from __future__ import annotations

import copy

import pytest

from superclaude.cli.asks import decision_decide as dd
from superclaude.cli.sweep import ask_format
from tests.asks import test_decision_consumers as consumers
from tests.asks.test_decision_decide_commands import (
    build,
    decided_of,
    dispatch_ask,
    pinned_clock,  # noqa: F401 - autouse
    proof,  # noqa: F401 - autouse: every asker is a proven worker
    result_json,
    run_json,
    seeded,
    write_result,
)
from tests.asks.test_decision_decide_commands import classified as classified_line
from tests.asks.test_decision_matching import ask_id

world = consumers.world

pytestmark = pytest.mark.usefixtures("every_depth")

ASK = "ask1:A:rec:a#0"
QUESTION = "Which store should hold the cache?"
LABELS = ["memory", "disk", "both"]
EFFECTS = ["fast, lost on restart", "slower, kept", "keeps a copy in each"]


def _request() -> dict:
    fields = {
        "question": QUESTION,
        "options": [
            {"label": label, "effect": effect} for label, effect in zip(LABELS, EFFECTS)
        ],
        "context": "The cache is read on every request.",
        "risk": "none",
        "evidence": [],
    }
    return dd.build_request(
        {"ask_id": ASK, "question": QUESTION},
        {"category": "open-decision", "fields": fields},
        run_id="20261222T120000Z-a1b2",
        output_dir="/tmp/decide/run",
    )


def success(**over) -> dict:
    """Facts of a Dispatch ask that passes every check; ``live`` is on."""
    facts = {
        "kind": "dispatch",
        "dispatch": "ctx_aaaa",
        "category": "open-decision",
        "quality": [],
        "question": QUESTION,
        "option_labels": list(LABELS),
        "option_effects": list(EFFECTS),
        "multi_select": False,
        "repeat": False,
        "result": {
            "schema": "decide-result/1",
            "state": "READY",
            "config": "standard",
            "depth": "standard",
            "decisions": [
                {
                    "id": "d1",
                    "status": "ok",
                    "pick_option_id": "o2",
                    "pick_text": "disk: slower, kept",
                    "confidence_level": "high",
                    "rationale": "It is kept.",
                }
            ],
        },
        "request": _request(),
        "recommend": {"label": "disk", "authority": "Agent triage", "reason": "kept"},
        "worker_confidence": None,
        "live": True,
    }
    facts.update(over)
    return facts


def with_row(**over) -> dict:
    facts = success()
    facts["result"]["decisions"][0].update(over)
    return facts


def test_the_success_facts_give_answer_and_the_live_gate_alone_turns_it_into_a_draft():
    out = dd.route(success())
    assert (out["route"], out["reason"]) == ("answer", "ok")
    assert (out["would_route"], out["would_reason"]) == ("answer", "ok")
    assert (out["pick_id"], out["pick_label"], out["confidence"]) == (
        "o2",
        "disk",
        "high",
    )
    assert out["matched"] is None

    draft = dd.route(success(live=False))
    assert (draft["route"], draft["reason"]) == ("escalate", "shadow_phase")
    assert (draft["would_route"], draft["would_reason"]) == ("answer", "ok")
    assert draft["pick_label"] == "disk"


def test_the_route_tokens_are_the_nineteen_of_the_rule_in_order():
    assert dd.ROUTE_TOKENS == (
        "ask_closed",
        "not_dispatch",
        "person_typed",
        "no_category",
        "bad_quality",
        "category_reserved",
        "reserved_action",
        "multi_question",
        "repeat",
        "no_result",
        "not_ready",
        "unknown_config",
        "not_verified",
        "row_failed",
        "no_pick",
        "confidence_low",
        "disagrees",
        "no_terminal",
        "shadow_phase",
    )
    assert len(dd.RESERVED_WORDS) == 42


def escalated(facts: dict, token: str):
    out = dd.route(facts)
    assert (out["route"], out["reason"]) == ("escalate", token), out
    assert (out["would_route"], out["would_reason"]) == ("escalate", token)
    return out


@pytest.mark.parametrize("kind", ["selection", "file", None])
def test_a_selection_or_file_question_is_not_dispatch(kind):
    escalated(success(kind=kind), "not_dispatch")


@pytest.mark.parametrize("kind", ["dispatch", "marker"])
@pytest.mark.parametrize("dispatch", [None, ""])
def test_an_asker_that_is_not_proven_is_not_dispatch(kind, dispatch):
    escalated(success(kind=kind, dispatch=dispatch), "not_dispatch")


@pytest.mark.parametrize("kind", ["dispatch", "marker"])
def test_a_proven_asker_of_either_kind_is_answered_only_with_live(kind):
    assert dd.route(success(kind=kind))["route"] == "answer"
    draft = dd.route(success(kind=kind, live=False))
    assert (draft["route"], draft["would_route"]) == ("escalate", "answer")


@pytest.mark.parametrize("category", [None, "", "bogus", "Open-Decision"])
def test_a_missing_or_invalid_category_gives_no_category(category):
    escalated(success(category=category), "no_category")


@pytest.mark.parametrize("quality", [["T1"], ["T5"], ["T10"], ["unparsed"]])
def test_a_hard_fail_quality_id_or_unparsed_gives_bad_quality(quality):
    escalated(success(quality=quality), "bad_quality")
    assert "unparsed" in dd.BAD_QUALITY and set(ask_format._HARD) <= dd.BAD_QUALITY


@pytest.mark.parametrize("category", ["high-stakes", "owner-only", "prior-answer"])
def test_the_three_reserved_categories_give_category_reserved(category):
    escalated(success(category=category), "category_reserved")


@pytest.mark.parametrize("entry", dd.RESERVED_WORDS)
@pytest.mark.parametrize("where", ["question", "label", "effect"])
def test_each_reserved_entry_fires_in_the_question_a_label_or_only_an_effect(
    entry, where
):
    facts = success()
    if where == "question":
        facts["question"] = f"Should we {entry} now?"
    elif where == "label":
        facts["option_labels"] = ["memory", f"Go {entry}", "both"]
    else:
        facts["option_effects"] = ["fast", f"will {entry} it", "keeps"]
    out = escalated(facts, "reserved_action")
    assert out["matched"] == entry


def test_the_reviewers_example_a_dropped_table_is_not_answered_by_rule():
    # a worker asks to drop a table with an open-decision category: no old stem matched it
    facts = success(question="Should I drop the legacy users table?")
    assert escalated(facts, "reserved_action")["matched"] == "drop"


@pytest.mark.parametrize(
    ("text", "entry"),
    [
        ("Deploy it to production", "deploy"),
        ("Upload the report", "upload"),
        ("Revert the change", "revert"),
        ("Reset the branch", "reset"),
        ("Send the answer to the team", "send"),
        ("Pay the invoice", "pay"),
        ("Subscribe to the feed", "subscrib"),
        ("Removing the folder", "remov"),
        ("Erase the cache", "eras"),
        ("Overwrite the file", "overwrit"),
        ("Truncating the log", "truncat"),
        ("Wipe the disk", "wipe"),
        ("Purge old data", "purg"),
        ("A purchase of credits", "purchas"),
        ("Rotate the key", "rotat"),
        ("Revoking access", "revok"),
        ("Share the secret", "secret"),
        ("A new credential", "credential"),
        ("Change the password", "password"),
        ("Migrating the data", "migrat"),
        ("Do a rollback", "rollback"),
        ("Roll back the change now", "roll back"),
        ("Restore the backup", "restor"),
        ("Disabling the check", "disabl"),
        # the irregular past forms that the stems "send" and "pay" cannot reach (Augment review)
        ("Should this email be sent?", "sent"),
        ("Should this invoice be paid?", "paid"),
    ],
)
def test_the_irreversible_action_stems_fire_in_inflected_forms(text, entry):
    escalated(success(question=text), "reserved_action")
    assert dd.reserved_match([text]) == entry


@pytest.mark.parametrize(
    ("word", "entry"),
    [
        ("merging", "merg"),
        ("deleted", "delet"),
        ("pushed", "push"),
        ("published", "publish"),
        ("granted", "grant"),
        ("approve the plan", "approv the plan"),
        ("closing the issue", "clos the issue"),
        ("plan approval", "plan approval"),
        ("Releasing", "releas"),
        ("PERMISSIONS", "permiss"),
        ("installed", "instal"),
        ("forced", "forc"),
    ],
)
@pytest.mark.parametrize("where", ["question", "label", "effect"])
def test_inflected_forms_fire_in_the_question_a_label_and_an_effect(word, entry, where):
    facts = success()
    if where == "question":
        facts["question"] = f"Is {word} the right call?"
    elif where == "label":
        facts["option_labels"] = ["memory", f"Keep {word}", "both"]
    else:
        facts["option_effects"] = ["fast", f"results in {word} of it", "keeps"]
    assert escalated(facts, "reserved_action")["matched"] == entry


@pytest.mark.parametrize(
    "text",
    ["cache", "emerging", "ergeless", "the plan is fine", "approval", "close it"],
)
def test_words_that_only_contain_a_stem_do_not_fire(text):
    # "ergeless" and "emerging" hold a stem inside a word; "approval" and "close it" lack a full phrase
    assert dd.reserved_match([text]) is None


@pytest.mark.parametrize(
    "facts",
    [{"multi_select": True}, {"quality": ["multi_question"]}],
)
def test_a_multi_select_or_a_multi_question_ask_gives_multi_question(facts):
    escalated(success(**facts), "multi_question")


def test_repeat_gives_repeat():
    escalated(success(repeat=True), "repeat")


def test_a_missing_result_gives_no_result():
    escalated(success(result=None), "no_result")


def test_a_state_other_than_ready_gives_not_ready():
    facts = success()
    facts["result"]["state"] = "PARTIAL"
    escalated(facts, "not_ready")


def test_a_config_other_than_the_requests_gives_unknown_config():
    facts = success()
    facts["result"]["config"] = "deep"
    escalated(facts, "unknown_config")
    facts["result"]["config"] = "v0"  # nor is a v0 result read as a standard one
    escalated(facts, "unknown_config")


@pytest.mark.parametrize("status", ["failed", "BLOCKED"])
def test_a_failed_decision_row_gives_row_failed(status):
    escalated(with_row(status=status), "row_failed")


@pytest.mark.parametrize("pick", [None, "o9", 3])
def test_a_null_or_unknown_pick_gives_no_pick(pick):
    out = escalated(with_row(pick_option_id=pick), "no_pick")
    assert out["pick_id"] is None and out["pick_label"] is None


@pytest.mark.parametrize("level", ["moderate", "low", None, "very high"])
def test_a_confidence_other_than_high_or_missing_gives_confidence_low(level):
    facts = success()
    if level is None:
        facts["result"]["decisions"][0].pop("confidence_level")
    else:
        facts["result"]["decisions"][0]["confidence_level"] = level
    escalated(facts, "confidence_low")


def test_a_pick_that_differs_from_the_recommendation_gives_disagrees_without_worker_confidence():
    facts = with_row(pick_option_id="o1")
    escalated(facts, "disagrees")
    facts["worker_confidence"] = "moderate"
    escalated(facts, "disagrees")


def test_a_disagreement_gives_answer_only_when_decide_and_the_worker_are_both_high():
    facts = with_row(pick_option_id="o1")
    facts["worker_confidence"] = "high"
    out = dd.route(facts)
    assert (out["route"], out["reason"], out["pick_label"]) == (
        "answer",
        "ok",
        "memory",
    )
    facts["result"]["decisions"][0]["confidence_level"] = "moderate"
    escalated(facts, "confidence_low")  # the worker alone is not enough


@pytest.mark.parametrize(
    "recommend", [None, {"label": "none", "authority": None, "reason": "x"}]
)
def test_no_recommendation_means_nothing_to_disagree_with(recommend):
    out = dd.route(success(recommend=recommend))
    assert (out["route"], out["reason"]) == ("answer", "ok")


def test_the_recommended_label_is_compared_case_insensitively():
    facts = success(recommend={"label": "  DISK ", "authority": "a", "reason": "r"})
    assert dd.route(facts)["route"] == "answer"


def test_an_unproven_screen_question_escalates_and_the_draft_still_shows_the_pick():
    out = escalated(success(kind="marker", dispatch=None), "not_dispatch")
    assert out["pick_label"] == "disk" and out["confidence"] == "high"


@pytest.mark.parametrize("live", [True, False])
def test_a_released_worker_never_gets_an_answer(live):
    escalated(success(released=True, live=live), "no_terminal")


def test_the_checks_run_in_the_documented_order():
    over = {"category": "high-stakes", "repeat": True, "result": None}
    facts = success(kind="marker", dispatch=None, person_typed=True, **over)
    assert dd.route(facts)["reason"] == "not_dispatch"
    facts = success(kind="marker", person_typed=True, **over)
    assert dd.route(facts)["reason"] == "person_typed"
    facts = with_row(pick_option_id="o1")
    facts["released"] = True
    assert dd.route(facts)["reason"] == "disagrees"
    assert dd.route(success(released=True))["reason"] == "no_terminal"
    facts = success(kind="marker", category="high-stakes", repeat=True, result=None)
    assert dd.route(facts)["reason"] == "category_reserved"
    facts = success(category="high-stakes", repeat=True, result=None)
    assert dd.route(facts)["reason"] == "category_reserved"
    facts = success(repeat=True, result=None, multi_select=True)
    assert dd.route(facts)["reason"] == "multi_question"
    facts = success(repeat=True, result=None)
    assert dd.route(facts)["reason"] == "repeat"
    assert dd.route(success(result=None))["reason"] == "no_result"


def test_route_does_not_change_its_input():
    facts = success()
    before = copy.deepcopy(facts)
    dd.route(facts)
    assert facts == before


# ------------------------------------------------------------------------ is_repeat


def answered(ask_id, attempt, route="answer", pipeline="standard", config="v0"):
    return {
        "ask_id": ask_id,
        "pipeline": pipeline,
        "config": config,
        "attempt": attempt,
        "route": route,
    }


def classified(question, worktree="issue-1623"):
    return {"fields": {"question": question}, "worktree": worktree}


ROW = {"ask_id": ASK, "worktree": "issue-1623", "question": QUESTION}


def test_the_same_ask_with_an_earlier_answer_of_another_attempt_is_a_repeat():
    lines = [answered(ASK, "run-1")]
    assert dd.is_repeat(ROW, {ASK: classified(QUESTION)}, lines, "run-2") is True


def test_the_line_of_this_runs_own_pipeline_config_and_attempt_never_counts():
    lines = [answered(ASK, "run-2")]
    cls = {ASK: classified(QUESTION)}
    assert dd.is_repeat(ROW, cls, lines, "run-2") is False
    assert (
        dd.is_repeat(ROW, cls, lines, "run-2", pipeline="standard", config="v0")
        is False
    )
    # the same attempt under another pipeline is not this run's own line
    assert dd.is_repeat(ROW, cls, lines, "run-2", pipeline="deep", config="v0") is True


def test_an_earlier_line_of_route_escalate_is_not_a_repeat():
    lines = [answered(ASK, "run-1", route="escalate")]
    assert dd.is_repeat(ROW, {ASK: classified(QUESTION)}, lines, "run-2") is False


def test_a_second_ask_of_the_same_worktree_with_the_same_question_is_a_repeat():
    other = "ask1:B:rec:b#0"
    cls = {
        ASK: classified(QUESTION),
        other: classified("  WHICH store   should hold the CACHE?  "),
    }
    assert dd.is_repeat(ROW, cls, [answered(other, "run-1")], "run-2") is True


def test_the_same_text_in_another_worktree_is_not_a_repeat():
    other = "ask1:B:rec:b#0"
    cls = {ASK: classified(QUESTION), other: classified(QUESTION, "issue-7")}
    assert dd.is_repeat(ROW, cls, [answered(other, "run-1")], "run-2") is False


def test_another_question_or_an_unanswered_twin_is_not_a_repeat():
    other = "ask1:B:rec:b#0"
    cls = {ASK: classified(QUESTION), other: classified("Another question?")}
    assert dd.is_repeat(ROW, cls, [answered(other, "run-1")], "run-2") is False
    cls[other] = classified(QUESTION)
    assert dd.is_repeat(ROW, cls, [], "run-2") is False
    assert (
        dd.is_repeat(ROW, cls, [answered(other, "run-1", route="escalate")], "run-2")
        is False
    )


def test_a_route_before_the_result_leaves_the_real_result_its_line(world, tmp_path):
    seeded(world, dispatch_ask(1), classified_line(1))
    _, built = build(world, tmp_path, 1)
    args = ("route", ask_id(1), "--run-dir", built["run_dir"], "--live")
    assert run_json(*args)[1]["status"] == "not_ready"
    write_result(built["run_dir"], result_json())
    assert run_json(*args)[1]["status"] == "applied"
    assert [d["status"] for d in decided_of(world)] == ["succeeded"]
