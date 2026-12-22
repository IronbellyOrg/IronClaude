"""Contract module: names, request/row/reply validation, result.json shape (synthetic data only)."""

from __future__ import annotations

import copy
import json

import pytest

from superclaude.cli.review.decide import contract

STARTED = "2026-12-17T10:00:00Z"
FINISHED = "2026-12-17T10:00:05Z"


def make_request(**over):
    request = {
        "schema": "decide-request/1",
        "run_id": "20261217T100000Z-synthetic",
        "output_dir": "/tmp/decide-synthetic/run",
        "repo": "IronbellyOrg/IronClaude",
        "config": "v0",
        "decisions": [
            {
                "id": "d1",
                "title": "Synthetic choice",
                "question": "Which colour should the synthetic bike shed be?",
                "options": [{"id": "o1", "text": "Red"}, {"id": "o2", "text": "Blue"}],
                "source_refs": [],
            }
        ],
    }
    request.update(over)
    return request


def make_row(**over):
    row = {
        "id": "d1",
        "pick_option_id": "o1",
        "pick_text": "Paint it red.",
        "confidence_level": "moderate",
        "rationale": "Red is cheaper and the synthetic goals favour cost.",
    }
    row.update(over)
    return row


def test_public_names():
    assert contract.SCHEMAS == {
        "request": "decide-request/1",
        "card": "decide-card/1",
        "result": "decide-result/1",
    }
    assert contract.SCHEMA_VERSION == 1
    assert set(contract.FORBIDDEN_FIELDS) == {
        "recommendation",
        "pick",
        "classification",
        "prior_verdict",
        "answer",
        "owner_answer",
        "human_answer",
    }


def test_valid_request_and_all_optional_fields():
    assert contract.validate_request(make_request()) == []
    full = make_request(
        depth="deep",
        call_cap=5,
        max_parallel={"seat": 2},
        stage_timeout_s=30.5,
        origin={"kind": "eval", "requested_by": "synthetic"},
        sources=["/tmp/a"],
    )
    assert contract.validate_request(full) == []
    assert contract.validate_request(make_request(max_parallel=3)) == []


@pytest.mark.parametrize("depth", ["quick", "standard", "deep"])
def test_depth_values_accepted(depth):
    assert contract.validate_request(make_request(depth=depth)) == []


@pytest.mark.parametrize("depth", ["fast", "", None, 3, "Deep"])
def test_depth_outside_the_three_is_rejected(depth):
    assert contract.validate_request(make_request(depth=depth))


@pytest.mark.parametrize("cap", [0, -1, True, 1.5, "3"])
def test_call_cap_lower_bound_and_type(cap):
    assert contract.validate_request(make_request(call_cap=cap))


@pytest.mark.parametrize(
    "key,value",
    [
        ("max_parallel", 0),
        ("max_parallel", {}),
        ("stage_timeout_s", 0),
        ("origin", "eval"),
        ("config", ""),
        ("repo", "SomeOther/Repo"),
        ("output_dir", "relative/dir"),
        ("run_id", ""),
    ],
)
def test_bad_optional_and_required_values(key, value):
    assert contract.validate_request(make_request(**{key: value}))


@pytest.mark.parametrize("field", contract.FORBIDDEN_FIELDS)
def test_forbidden_field_top_level_and_in_row(field):
    top = make_request(**{field: "x"})
    assert any(field in p for p in contract.validate_request(top))
    row = make_request()
    row["decisions"][0][field] = "x"
    assert any(field in p for p in contract.validate_request(row))


@pytest.mark.parametrize("key", contract.REQUIRED_KEYS)
def test_missing_required_key(key):
    request = make_request()
    del request[key]
    assert any(key in p for p in contract.validate_request(request))


def test_decision_and_option_shape_problems():
    request = make_request()
    request["decisions"].append(copy.deepcopy(request["decisions"][0]))
    assert any("duplicate id" in p for p in contract.validate_request(request))
    request = make_request()
    request["decisions"][0]["options"].append({"id": "o1", "text": "again"})
    assert any("duplicate option id" in p for p in contract.validate_request(request))
    assert contract.validate_request(make_request(decisions="x"))
    assert contract.validate_request([])


def test_validate_row_accepts_reply_row_and_result_row():
    assert contract.validate_row(make_row()) == []
    assert contract.validate_row(make_row(pick_option_id=None)) == []
    assert (
        contract.validate_row(make_row(**{"class": "OPEN", "status": "failed"})) == []
    )


@pytest.mark.parametrize(
    "over,needle",
    [
        ({"id": ""}, "id"),
        ({"pick_option_id": 3}, "pick_option_id"),
        ({"pick_text": 3}, "pick_text"),
        ({"rationale": 3}, "rationale"),
        ({"rationale": "word " * 151}, "150"),
        ({"confidence_level": "certain"}, "confidence_level"),
        ({"confidence_level": None}, "confidence_level"),
        ({"class": "MAYBE"}, "class"),
        ({"status": "done"}, "status"),
    ],
)
def test_validate_row_problems(over, needle):
    assert any(needle in p for p in contract.validate_row(make_row(**over)))


def test_validate_row_exactly_150_words_passes_and_missing_keys_fail():
    assert contract.validate_row(make_row(rationale="word " * 150)) == []
    row = make_row()
    del row["rationale"]
    del row["pick_text"]
    problems = contract.validate_row(row)
    assert "missing key: rationale" in problems and "missing key: pick_text" in problems
    assert contract.validate_row("nope")


def test_validate_reply_names_each_cause():
    request = make_request()
    ok = {"decisions": [make_row()]}
    assert contract.validate_reply(ok, request) == []
    bad = contract.validate_reply(
        {"decisions": [make_row(pick_option_id="o9")]}, request
    )
    assert bad == ["d1: option id not in the request"]
    assert contract.validate_reply(None, request) == ["d1: " + contract.BAD_REPLY]
    assert contract.validate_reply({"decisions": []}, request) == [
        "d1: missing decision id"
    ]
    dup = {"decisions": [make_row(), make_row()]}
    assert contract.validate_reply(dup, request) == ["d1: duplicate decision id"]
    extra = {"decisions": [make_row(), make_row(id="zz")]}
    assert contract.validate_reply(extra, request) == ["extra decision id: zz"]
    assert contract.validate_reply(
        {"decisions": [make_row()]}, make_request(run_id="")
    )[0].startswith("request:")


# ---- compatibility with contract sections 4 and 5 (M12) ----

RESULT_TYPES = {
    "schema": str,
    "run_id": str,
    "config": str,
    "depth": str,
    "state": str,
    "exit_code": int,
    "pack_path": type(None),
    "blocked_ids": list,
    "decisions": list,
    "engine_schemas": dict,
    "calls": dict,
    "models_path": str,
    "started_at": str,
    "finished_at": str,
}
ROW_REQUIRED = {
    "id": str,
    "class": str,
    "status": str,
    "pick_option_id": (str, type(None)),
    "pick_text": str,
    "rationale": str,
}


def check_against_contract(result, request):
    for key, typ in RESULT_TYPES.items():
        assert key in result, key
        assert isinstance(result[key], typ), key
    assert result["schema"] == "decide-result/1"
    assert result["state"] in {"READY", "PARTIAL", "EMPTY", "AWAITING_OWNER"}
    assert result["exit_code"] in {0, 20, 21, 22, 1, 2}
    assert {"used", "cap", "by_stage"} <= set(result["calls"])
    assert isinstance(result["calls"]["used"], int)
    assert isinstance(result["calls"]["cap"], int)
    assert isinstance(result["calls"]["by_stage"], dict)
    assert result["models_path"].startswith("/")
    for stamp in (result["started_at"], result["finished_at"]):
        assert stamp.endswith("Z")
    assert [r["id"] for r in result["decisions"]] == [
        d["id"] for d in request["decisions"]
    ]
    for row in result["decisions"]:
        for key, typ in ROW_REQUIRED.items():
            assert isinstance(row[key], typ), key
        assert row["class"] in {"DECIDED", "LOCKED", "MOVED", "OPEN"}
        assert row["status"] in {"ok", "BLOCKED", "failed"}
        assert "card_path" not in row
        assert len(row["rationale"].split()) <= 150
        if "confidence_level" in row:
            assert row["confidence_level"] in {"high", "moderate", "low"}
        if row["status"] == "failed":
            assert row["pick_option_id"] is None and row["pick_text"] == ""
        assert contract.validate_row(row) == []
    if result["state"] != "READY":
        assert isinstance(result["reason"], str) and result["reason"]


@pytest.mark.parametrize(
    "rows,state,code",
    [
        ([make_row()], "READY", 0),
        ([make_row(pick_option_id=None)], "PARTIAL", 20),
    ],
)
def test_written_result_matches_contract_sections_4_and_5(tmp_path, rows, state, code):
    request = make_request(output_dir=str(tmp_path), origin={"kind": "eval"})
    out = tmp_path / "result.json"
    assert (
        contract.write_result(out, request, rows, "/tmp/m.jsonl", STARTED, FINISHED)
        == code
    )
    result = json.loads(out.read_text())
    assert result["state"] == state and result["exit_code"] == code
    check_against_contract(result, request)
    assert result["origin"] == {"kind": "eval"}
    assert result["calls"] == {"used": 1, "cap": 1, "by_stage": {"v0": 1}}
    assert result["depth"] == "standard" and result["config"] == "v0"
