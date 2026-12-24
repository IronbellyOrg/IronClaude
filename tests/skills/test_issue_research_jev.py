"""Tests made for the Jev arm of the issue 1104 runner: fake Jev, no network.

Jev is not a language model. It is asked typed yes/no questions and returns a probability
for each, so these tests check the request, the probabilities, the rule and the threshold,
never a reply text.
"""

# ruff: noqa: F811 (the imported fixtures are used as test parameters)

from __future__ import annotations

import io
import json
import re
import urllib.error

import pytest

from tests.skills.test_issue_research_runner import (
    KEY,
    RESEARCH,
    USAGE,
    ctx,  # noqa: F401
    default_config_dir,  # noqa: F401
    fake,  # noqa: F401
    freeze,
    jev,  # noqa: F401
    measure,
    measured,
    model,  # noqa: F401
    probe,
    ready,  # noqa: F401
    runner,
    small_issues,
)

CONF = json.loads((RESEARCH / "manifest.json").read_text(encoding="utf-8"))
NAMES = list(CONF["settings"]["jev_questions"])
RULE = CONF["settings"]["jev_calibration"]
ONE = {"q0": {"type": "noul", "instructions": "?"}}


# ------------------------------------------------------------------------- request shape


def test_one_typed_question_per_judgement_and_issue():
    text = "# Description given to /sc:issue --create\n\nnew text\n"
    state, questions = runner.jev_request(CONF, text, [(7, "#7 a"), (9, "#9 b")])
    # the case file's heading names a command, so it is not sent; nor is an issue list
    assert state == {"new_issue": "new text"}
    assert list(questions) == [f"i{n}_{name}" for n in (7, 9) for name in NAMES]
    for qid, question in questions.items():
        assert question["type"] == "noul"
        assert set(question["criteria"]) == {"true", "false"}
        line = "#7 a" if qid.startswith("i7_") else "#9 b"
        assert question["instructions"]["existing_issue"] == line
        asked = question["instructions"]["question"]
        # one judgement, about the two named things, with no list of alternatives
        assert asked.endswith("?") and asked.count("?") == 1
        assert " or be " not in asked and "Could" not in asked
        assert "`new_issue`" in asked and "`existing_issue`" in asked


def test_the_questions_are_not_a_rewritten_model_prompt():
    text = json.dumps(CONF["settings"]["jev_questions"]).lower()
    for word in ("you are", "reply with", "read ", "answer", "duplicate", "overlap"):
        assert word not in text


def test_the_request_on_the_wire(ctx, jev):
    jev.usage = USAGE
    state, questions = runner.jev_request(CONF, "new", [(7, "#7 a")])
    call = runner.call_jev(runner.manifest(ctx), state, questions)
    assert call.status == "ok" and jev.posts == [
        {"model": "jev-1.14.0", "state": state, "questions": questions}
    ]


# ------------------------------------------------------------------ probabilities, limits


def test_probabilities_are_parsed_per_question(ctx, jev):
    jev.probability = {"i7_same_code": 0.81, "i7_shared_work": 0, 7: 0.25}
    state, questions = runner.jev_request(CONF, "new", [(7, "#7 a")])
    call = runner.call_jev(runner.manifest(ctx), state, questions)
    got = runner.jev_probabilities(CONF, 7, call.answers)
    assert dict(zip(NAMES, got)) == {
        "shared_work": 0.0,
        "same_code": 0.81,
        "needs_existing": 0.25,
        "needed_by_existing": 0.25,
    }
    assert all(type(value) is float for value in got)


def test_questions_are_split_and_one_issue_stays_in_one_request():
    lines = [(n, f"#{n} [OPEN] x") for n in range(70)]
    batches = list(runner.jev_batches(CONF, "new", lines))
    assert [len(b) for b in batches] == [32, 32, 6]  # 128 questions, 4 each
    assert [n for batch in batches for n, _ in batch] == list(range(70))


def test_a_long_state_and_long_lines_stay_under_the_token_limits():
    description = "d" * 60_000  # about 15,000 tokens of state in every request
    lines = [(n, "word " * 600) for n in range(100)]
    batches = list(runner.jev_batches(CONF, description, lines))
    assert len(batches) > 4 and sum(map(len, batches)) == 100
    for batch in batches:
        state, questions = runner.jev_request(CONF, description, batch)
        total = len(json.dumps(state)) + len(json.dumps(questions))
        assert total / 4 <= 48_000 and len(questions) == len(batch) * len(NAMES)
        for question in questions.values():
            assert (len(json.dumps(state)) + len(json.dumps(question))) / 4 <= 30_000


@pytest.mark.parametrize(("state", "line"), [(130_000, 10), (10, 200_000)])
def test_what_cannot_fit_is_refused_and_never_cut(state, line):
    with pytest.raises(runner.Stop, match="#7 do not fit"):
        list(runner.jev_batches(CONF, "d" * state, [(7, "x" * line)]))


# ------------------------------------------------------------- the rule and calibration


@pytest.mark.parametrize(
    ("scores", "threshold"),
    [
        ([0.9, 0.3], 0.25),  # just under the weakest target
        ([0.317], 0.26),  # rounded down, never up
        ([0.99, 0.98], 0.7),  # the ceiling
        ([0.9, 0.02], 0.05),  # the floor
    ],
)
def test_the_threshold_rule(scores, threshold):
    assert runner.threshold_for(scores, RULE) == threshold


@pytest.mark.parametrize(("probability", "kept"), [(0.3, True), (0.2999, False)])
def test_an_issue_is_kept_when_any_one_question_reaches_the_threshold(
    ready, model, jev, probability, kept
):
    jev.probability = {"i10_needs_existing": probability}
    freeze(ready)  # the fixture's threshold is 0.3
    result = measured(ready, arm="jev")["attempts"][0]
    assert result["target_flagged"] is kept
    assert result["flagged"] == ([10] if kept else [])
    assert result["jev_probabilities"]["10"] == [0.01, 0.01, probability, 0.01]
    assert result["jev_target"]["score"] == probability


@pytest.fixture
def uncalibrated(ready, fake):
    conf = runner.manifest(ready)
    del conf["calibration"]
    runner.save_manifest(ready, conf)
    return ready


def test_calibration_uses_the_labelled_development_pairs_only(
    uncalibrated, jev, capsys
):
    # #13 is in no development pair and 21 is also the hold-out: the pool order is kept
    jev.probability = {10: 0.6, 11: 0.42, 13: 0.99}
    assert runner.cmd_calibrate(uncalibrated, None) == 0
    conf = runner.manifest(uncalibrated)
    assert conf["calibration"]["threshold"] == 0.37
    assert conf["calibration"]["scores"] == {"p20-10": [0.6] * 4, "p21-11": [0.42] * 4}
    assert all("/sc:issue" not in body["state"]["new_issue"] for body in jev.posts)
    asked = sorted(qid.split("_")[0] for body in jev.posts for qid in body["questions"])
    assert asked == ["i10"] * 4 + ["i11"] * 4  # the targets, nothing else
    out = capsys.readouterr().out
    assert "development pairs: 2" in out and "threshold: 0.37" in out
    assert KEY not in out and "title " not in out


def test_calibration_never_reads_the_hold_out(uncalibrated, jev):
    conf = runner.manifest(uncalibrated)
    conf["holdout"]["pairs"] = [[99, 98]]  # no case folder and no record exist
    runner.save_manifest(uncalibrated, conf)
    assert runner.cmd_calibrate(uncalibrated, None) == 0
    assert len(jev.posts) == 2


def test_a_failed_calibration_saves_nothing(uncalibrated, jev):
    jev.timeout = True
    with pytest.raises(runner.Stop, match="nothing was saved"):
        runner.cmd_calibrate(uncalibrated, None)
    assert "calibration" not in runner.manifest(uncalibrated)


CHANGES = ["none yet", "a question", "the model", "the rule", "the pairs",
           "a case file", "the request code"]  # fmt: skip


@pytest.mark.parametrize("change", CHANGES)
def test_freeze_needs_a_threshold_chosen_under_these_requests(
    ready, monkeypatch, change
):
    conf = runner.manifest(ready)
    if change == "none yet":
        del conf["calibration"]
    elif change == "a question":
        conf["settings"]["jev_questions"]["same_code"]["ask"] += " "
    elif change == "the model":
        conf["settings"]["jev_model"] = "jev-1.16.0"
    elif change == "the rule":
        conf["settings"]["jev_calibration"]["margin"] = 0.1
    elif change == "the pairs":
        conf["pairs"] = conf["pairs"][::-1]
    elif change == "a case file":
        path = ready.data / "cases/s0/p20-10/description.md"
        path.write_text(path.read_text() + "more\n")
    else:
        built = runner.jev_request
        monkeypatch.setattr(
            runner, "jev_request", lambda c, text, batch: built(c, text + "x", batch)
        )
    runner.save_manifest(ready, conf)
    with pytest.raises(runner.Stop, match="run calibrate"):
        freeze(ready)


# -------------------------------------------------------------------- address and outage


@pytest.mark.parametrize(
    ("url", "sent"),
    [
        ("https://jev.example.invalid", True),
        ("http://127.0.0.1:4000", True),
        ("http://localhost:4000", True),
        ("http://10.0.0.5:4000", True),  # our gateway: private and Tailscale ranges
        ("http://192.168.133.101:4000/cli/typesafe/v1/systemone", True),
        ("http://100.64.0.9:4000", True),
        ("http://8.8.8.8:4000", False),  # any outside address needs https
        ("http://jev.example.invalid", False),
    ],
)
def test_jev_address_rule(ctx, jev, monkeypatch, url, sent):
    monkeypatch.setenv("JEV_API_URL", url)
    jev.usage = USAGE
    calls = runner.send_jev(runner.manifest(ctx), [({}, ONE)])
    assert len(jev.posts) == sent and (calls[0].status == "ok") is sent
    if not sent:
        assert "unencrypted" in calls[0].reason and url not in calls[0].reason


@pytest.mark.parametrize(
    ("code", "tries"), [(401, 1), (403, 1), (500, 1), (502, 1), (429, 4), (529, 4)]
)
def test_a_refusal_or_outage_is_not_an_answer(ctx, fake, monkeypatch, code, tries):
    waits, sent = [], []
    monkeypatch.setattr(runner.time, "sleep", waits.append)

    def post(url, headers, data, timeout):
        sent.append(data)
        raise urllib.error.HTTPError(url, code, KEY, {}, io.BytesIO(data))

    monkeypatch.setattr(runner, "http_post", post)
    call = runner.call_jev(runner.manifest(ctx), {}, ONE)
    assert call.status == "infra" and call.reason == f"HTTP {code}"
    assert call.answers == {} and call.tokens == {}  # nothing is read from the body
    assert len(sent) == tries and waits == [2, 8, 30][: tries - 1]


@pytest.mark.parametrize(("header", "waited"), [({}, 2), ({"Retry-After": "7"}, 7)])
def test_a_rate_limited_request_is_asked_again(ctx, jev, monkeypatch, header, waited):
    waits = []
    monkeypatch.setattr(runner.time, "sleep", waits.append)
    jev.usage = USAGE
    answer = runner.http_post

    def post(url, headers, data, timeout):
        if not waits:
            raise urllib.error.HTTPError(url, 429, "busy", header, io.BytesIO(b""))
        return answer(url, headers, data, timeout)

    monkeypatch.setattr(runner, "http_post", post)
    call = runner.call_jev(runner.manifest(ctx), {}, ONE)
    assert call.status == "ok" and waits == [waited]


@pytest.mark.parametrize(
    ("setup", "questions", "status"),
    [
        ({}, 129, "invalid"),
        ({"probability": 1.5}, 1, "invalid"),
        ({"model": "jev-1.13.0"}, 1, "unavailable"),
        ({"drop_usage": True}, 1, "unavailable"),
        ({"timeout": True}, 1, "infra"),
        ({"cut_off": True}, 1, "infra"),
        (
            {"body": {"model": "jev-1.14.0", "answers": {"q0": 0.5}, "usage": USAGE}},
            1,
            "invalid",
        ),
        (
            {"body": {"model": "jev-1.14.0", "answers": [1], "usage": USAGE}},
            1,
            "invalid",
        ),
        # without both usage figures a reply is unavailable, whatever else it holds
        ({"body": [1]}, 1, "unavailable"),
        ({"body": {}}, 1, "unavailable"),
        ({"raw": b""}, 1, "unavailable"),
        ({"raw": b"<html>"}, 1, "unavailable"),
        ({"body": {"answers": {"q0": 0.5}}}, 1, "unavailable"),
        ({"body": {"answers": [], "usage": [1]}}, 1, "unavailable"),
        (
            {"body": {"model": "jev-1.14.0", "usage": {"input_tokens": 1}}},
            1,
            "unavailable",
        ),
        ({"probability": 1.5, "drop_usage": True}, 1, "unavailable"),
        ({"probability": 1.5, "model": "jev-1.13.0"}, 1, "unavailable"),
    ],
)
def test_jev_failures_are_recorded(ctx, fake, setup, questions, status):
    fake.jev.update(setup)
    asked = {f"q{i}": {"type": "noul", "instructions": "?"} for i in range(questions)}
    call = runner.call_jev(runner.manifest(ctx), {}, asked)
    assert call.status == status and call.reason
    if questions > 128:
        assert fake.posts == []


# ------------------------------------------------------------------------- served model


def test_the_probe_asks_the_screen_s_own_shape_and_records_the_served_model(ctx, fake):
    _, result = probe(ctx)
    assert result["arms"]["jev"]["status"] == "pass"
    assert result["jev"]["served"] == ["jev-1.14.0"]
    (body,) = fake.posts
    assert body["model"] == "jev-1.14.0" and body["state"]["new_issue"]
    assert list(body["questions"]) == [f"i1_{name}" for name in NAMES]


@pytest.mark.parametrize("served", ["jev-latest", "typesafe/jev-1.14.0", "jev-1.13.0"])
def test_any_other_served_name_fails_the_probe(ctx, fake, served):
    fake.jev["model"] = served
    _, result = probe(ctx)
    assert result["arms"]["jev"]["status"] == "fail"
    assert "returned model differs" in result["arms"]["jev"]["reason"]
    assert result["jev"]["served"] == [served]


# ---------------------------------------------------------------- the arm and its scores


def test_jev_screens_and_the_judge_gets_what_it_keeps(ready, model, jev):
    freeze(ready)  # the fake scores #10 at 0.3 and #11 at 0.29
    result = measured(ready, arm="jev")["attempts"][0]
    assert result["flagged"] == [10] and result["found"] is True
    group = model.asked[0][3]["group-1.md"]
    assert re.findall(r"(?m)^=+ issue #(\d+) ", group) == ["10"]
    assert not any("index-1.txt" in files for _, _, files, _ in model.asked)
    assert result["jev_tokens"] == {"input": 1000, "output": 7}
    assert result["tokens"]["input"] == 10  # the judge alone
    assert result["input_total"] == 10 + 2 + 3 + 1000
    others = len(small_issues()) - 1
    assert result["jev_target"] == {
        "score": 0.3,
        "rank": 1,
        "kept": 1,
        "candidates": others,
    }


@pytest.mark.parametrize(
    ("change", "status", "stored"),
    [
        ({"timeout": True}, "infra", {}),
        ({"usage": {}}, "unavailable", {}),
        ({"usage": {"input_tokens": 1000}}, "unavailable", {"input": 1000}),
        ({"usage": {"output_tokens": 7}}, "unavailable", {"output": 7}),
    ],
)
def test_a_failed_jev_call_stores_only_reported_counts(
    ready, model, jev, change, status, stored
):
    vars(jev).update(change)
    freeze(ready)
    record_ = measured(ready, arm="jev")
    result = record_["attempts"][0]
    assert record_["status"] == status and result["jev_tokens"] == stored
    assert result["input_total"] is None and result["found"] is None
    assert result["retries"] == 0 and model.asked == []
    assert "jev_target" not in result


def test_a_jev_reply_invalid_twice_keeps_both_counts(ready, model, jev):
    jev.probability = {10: 1.5}
    freeze(ready)
    record_ = measured(ready, arm="jev")
    result = record_["attempts"][0]
    assert record_["status"] == "invalid"
    assert result["calls"] == 2 and result["retries"] == 1
    assert result["jev_tokens"] == {"input": 2000, "output": 14}
    assert result["input_total"] == 2000 and model.asked == []


def test_an_unset_jev_variable_sends_nothing(ready, model, jev, monkeypatch):
    freeze(ready)
    monkeypatch.delenv("JEV_API_URL")
    assert measured(ready, arm="jev")["status"] == "infra"
    assert jev.posts == []


def test_jev_on_ten_thousand_screens_only(ready, model, jev):
    jev.probability = {10: 0.3}
    freeze(ready)
    result = measured(ready, arm="jev", set_name="s10k")["attempts"][0]
    assert result["flagged"] == [10] and result["target_flagged"] is True
    assert result["found"] is None and model.asked == []


def test_the_score_and_report_give_jev_s_probabilities(ready, model, jev):
    jev.probability = {10: 0.9, 11: 0.4, 12: 0.5}
    freeze(ready)
    measure(ready, arm="jev")
    assert runner.cmd_score(ready, None) == 0
    results = runner.read_json(ready.research / "results.json")
    (row,) = [r for r in results["rows"] if (r["arm"], r["set"]) == ("jev", "s0")]
    assert row["jev_probabilities"] == {
        "measured": 2,
        "lowest_score": 0.4,
        "median_score": 0.65,
        "worst_rank": 3,  # #10 and #12 score above the target #11
        "median_kept": 3,
        "candidates": len(small_issues()) - 1,
    }
    assert [p["jev_score"] for p in row["per_pair"]] == [0.9, 0.4]
    text = runner.render_report(results, runner.manifest(ready))
    assert "## Jev probabilities" in text and "| s0 | 2 | 0.400 | 0.650 |" in text
    assert "kept when any of them reaches 0.3" in text
