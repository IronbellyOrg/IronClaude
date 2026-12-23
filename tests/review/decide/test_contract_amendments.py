"""Merge amendments A1 to A9 of the decide contract (source section 4.1). Invented text only."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import decision_decide as dd
from superclaude.cli.main import main
from superclaude.cli.review.decide import contract

STARTED = "2026-12-23T10:00:00Z"
FINISHED = "2026-12-23T10:00:05Z"


@pytest.fixture(autouse=True)
def every_depth(monkeypatch):
    """The deeper paths are switched off as shipped (test_switched_off.py); test them here."""
    monkeypatch.setattr(contract, "NOT_READY", ())
    monkeypatch.setattr(dd, "DEPTHS_READY", True)


def make_request(tmp_path: Path, **over):
    request = {
        "schema": "decide-request/1",
        "run_id": "20261223T100000Z-synthetic",
        "output_dir": str(tmp_path / "run"),
        "repo": "IronbellyOrg/IronClaude",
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


def row(**over):
    base = {
        "id": "d1",
        "pick_option_id": "o1",
        "pick_text": "Paint it red.",
        "confidence_level": "moderate",
        "rationale": "Red is cheaper in the synthetic case.",
    }
    base.update(over)
    return base


def write(tmp_path, request, rows=None, **kwargs):
    out = tmp_path / "result.json"
    code = contract.write_result(
        out,
        request,
        [row()] if rows is None else rows,
        "/tmp/m.jsonl",
        STARTED,
        FINISHED,
        **kwargs,
    )
    return code, (json.loads(out.read_text()) if out.exists() else None)


def intake(tmp_path, request):
    path = tmp_path / "request.json"
    path.write_text(json.dumps(request), encoding="utf-8")
    return CliRunner().invoke(
        main, ["review", "decide", "intake", "--request", str(path)]
    )


# ---- A1: depth and config ----


def test_config_deep_with_depth_quick_exits_2(tmp_path):
    request = make_request(tmp_path, config="deep", depth="quick")
    assert contract.validate_request(request)
    assert intake(tmp_path, request).exit_code == 2


@pytest.mark.parametrize("config", sorted(contract.CONFIG_DEPTH))
def test_config_alone_gives_its_own_depth(tmp_path, config):
    request = make_request(tmp_path, config=config)
    assert contract.validate_request(request) == []
    assert contract.resolve_config_depth(request) == (
        config,
        contract.CONFIG_DEPTH[config],
    )
    pack = None if config in contract.PACKLESS_CONFIGS else str(tmp_path / "pack.md")
    code, result = write(tmp_path, request, pack_path=pack)
    assert code == 0
    assert (
        result["config"] == config and result["depth"] == contract.CONFIG_DEPTH[config]
    )


def test_config_deep_alone_runs_deep(tmp_path):
    request = make_request(tmp_path, config="deep")
    code, result = write(tmp_path, request, pack_path=str(tmp_path / "pack.md"))
    assert code == 0 and (result["config"], result["depth"]) == ("deep", "deep")


def test_a_config_with_the_matching_depth_is_accepted(tmp_path):
    assert (
        contract.validate_request(
            make_request(tmp_path, config="quick-duo", depth="quick")
        )
        == []
    )


@pytest.mark.parametrize(
    "depth,config", [("quick", "quick-t3"), ("standard", "standard"), ("deep", "deep")]
)
def test_depth_alone_picks_the_configuration_of_that_depth(tmp_path, depth, config):
    request = make_request(tmp_path, depth=depth)
    assert contract.resolve_config_depth(request) == (config, depth)


def test_neither_config_nor_depth_gives_standard_and_standard(tmp_path):
    request = make_request(tmp_path)
    assert contract.validate_request(request) == []
    assert contract.resolve_config_depth(request) == ("standard", "standard")
    code, result = write(tmp_path, request, pack_path=str(tmp_path / "pack.md"))
    assert code == 0 and (result["config"], result["depth"]) == ("standard", "standard")


@pytest.mark.parametrize("depth", ["quick", "standard", "deep"])
def test_v0_accepts_any_depth_and_echoes_it(tmp_path, depth):
    request = make_request(tmp_path, config="v0", depth=depth)
    assert contract.validate_request(request) == []
    code, result = write(tmp_path, request)
    assert code == 0 and result["config"] == "v0" and result["depth"] == depth


def test_an_unlisted_config_name_stays_accepted_with_the_given_depth(tmp_path):
    request = make_request(tmp_path, config="panel-small3", depth="deep")
    assert contract.validate_request(request) == []
    assert contract.resolve_config_depth(request) == ("panel-small3", "deep")


# ---- A2: pack_path ----


def test_pack_path_is_null_only_for_empty_and_v0(tmp_path):
    quick = make_request(tmp_path, config="quick-t3")
    code, result = write(tmp_path, quick, pack_path=str(tmp_path / "pack.md"))
    assert code == 0 and result["pack_path"] == str(tmp_path / "pack.md")
    (tmp_path / "result.json").unlink()
    code, result = write(tmp_path, quick)  # a quick run with no pack is refused
    assert code == 2 and result is None
    code, result = write(tmp_path, make_request(tmp_path, config="v0"))
    assert code == 0 and result["pack_path"] is None
    (tmp_path / "result.json").unlink()
    code, _ = write(
        tmp_path, make_request(tmp_path, config="v0"), pack_path=str(tmp_path / "p.md")
    )
    assert code == 2  # v0 never names a pack
    empty = make_request(tmp_path, config="standard", decisions=[])
    code, result = write(tmp_path, empty, rows=[])
    assert code == 21 and result["pack_path"] is None


def test_the_v0_prompt_on_a_tier_2_worker_has_no_pack(tmp_path):
    request = make_request(tmp_path, config="quick-worker-tier2")
    code, result = write(tmp_path, request)
    assert code == 0 and result["pack_path"] is None


def test_a_relative_pack_path_is_refused(tmp_path):
    request = make_request(tmp_path, config="quick-t3")
    assert write(tmp_path, request, pack_path="pack.md")[0] == 2


# ---- A3: PARTIAL for a quick run ----


def test_a_quick_run_with_a_failed_row_is_partial_exit_20(tmp_path):
    request = make_request(tmp_path, config="quick-t3")
    code, result = write(
        tmp_path,
        request,
        rows=[row(pick_option_id="o9")],
        pack_path=str(tmp_path / "pack.md"),
    )
    assert code == 20 and result["state"] == "PARTIAL" and result["exit_code"] == 20
    assert result["decisions"][0]["status"] == "failed"
    assert result["decisions"][0]["pick_option_id"] is None


def test_a_quick_run_stopped_by_the_call_cap_is_partial_and_names_the_blocked_row(
    tmp_path,
):
    two = make_request(tmp_path, config="quick-t3")
    two["decisions"].append({**two["decisions"][0], "id": "d2"})
    code, result = write(
        tmp_path,
        two,
        rows=[row()],
        pack_path=str(tmp_path / "pack.md"),
        blocked={"d2": "cap reached"},
    )
    assert code == 20 and result["state"] == "PARTIAL"
    assert result["blocked_ids"] == ["d2"]
    blocked = result["decisions"][1]
    assert blocked["status"] == "BLOCKED" and blocked["pick_option_id"] is None
    assert "cap reached" in result["reason"]


def test_a_blocked_id_that_is_not_a_decision_is_refused(tmp_path):
    request = make_request(tmp_path, config="quick-t3")
    code, _ = write(
        tmp_path,
        request,
        pack_path=str(tmp_path / "pack.md"),
        blocked={"zz": "cap reached"},
    )
    assert code == 2


# ---- A4: the optional result fields ----

EXTRAS = {
    "verified": False,
    "checks_run": [],
    "preflight_calls": 2,
    "panel_resolution_path": "/tmp/run/panel-resolution.json",
    "invalid_calls": ["a1"],
    "panel": {"template_id": "decide-quick-t3", "seats": [{"slot_id": "quick"}]},
    "timings": {"panel_s": 1.5, "smoke_s": 3.0},
}


def test_the_seven_optional_fields_are_written_as_given(tmp_path):
    request = make_request(tmp_path, config="quick-t3")
    code, result = write(
        tmp_path, request, pack_path=str(tmp_path / "pack.md"), extra=EXTRAS
    )
    assert code == 0
    for key, value in EXTRAS.items():
        assert result[key] == value


def test_a_full_pipeline_run_may_be_verified_but_quick_and_v0_may_not(tmp_path):
    deep = make_request(tmp_path, config="deep")
    code, result = write(
        tmp_path,
        deep,
        pack_path=str(tmp_path / "pack.md"),
        extra={"verified": True, "checks_run": ["pack"]},
    )
    assert code == 0 and result["verified"] is True
    assert contract.validate_result_extras({"verified": True}, "quick-t3")
    assert contract.validate_result_extras({"verified": True}, "v0")
    assert contract.validate_result_extras({"checks_run": ["pack"]}, "quick-duo")
    assert (
        contract.validate_result_extras(
            {"verified": False, "checks_run": []}, "quick-duo"
        )
        == []
    )


@pytest.mark.parametrize(
    "extra",
    [
        {"unknown": 1},
        {"verified": "yes"},
        {"preflight_calls": -1},
        {"preflight_calls": True},
        {"panel_resolution_path": "relative.json"},
        {"invalid_calls": [""]},
        {"panel": []},
        {"timings": []},
        {"timings": {"panel_s": "fast"}},
    ],
)
def test_a_bad_optional_field_is_refused(tmp_path, extra):
    request = make_request(tmp_path, config="quick-t3")
    assert (
        write(tmp_path, request, pack_path=str(tmp_path / "pack.md"), extra=extra)[0]
        == 2
    )


def test_panel_s_null_needs_a_reason_and_a_reason_is_accepted(tmp_path):
    """Carried finding N3: a missing run clock gives `panel_s` null with a reason, never 0."""
    request = make_request(tmp_path, config="quick-t3")
    pack = str(tmp_path / "pack.md")
    bare = {"timings": {"panel_s": None}}
    assert write(tmp_path, request, pack_path=pack, extra=bare)[0] == 2
    blank = {"timings": {"panel_s": None, "panel_s_reason": "  "}}
    assert write(tmp_path, request, pack_path=pack, extra=blank)[0] == 2
    good = {"timings": {"panel_s": None, "panel_s_reason": "no run clock"}}
    code, result = write(tmp_path, request, pack_path=pack, extra=good)
    assert code == 0
    assert result["timings"] == {"panel_s": None, "panel_s_reason": "no run clock"}


def test_the_default_result_has_no_optional_fields(tmp_path):
    code, result = write(tmp_path, make_request(tmp_path, config="v0"))
    assert code == 0
    for key in contract.RESULT_EXTRA_KEYS:
        assert key not in result


# ---- A6, A8: origin.reply_route and preflight_ref ----


def test_a_request_with_preflight_ref_and_reply_route_validates(tmp_path):
    request = make_request(
        tmp_path,
        config="quick-t3",
        preflight_ref=str(tmp_path / "preflight-record.json"),
        origin={"kind": "coordinator", "reply_route": "dispatch-reply"},
    )
    assert contract.validate_request(request) == []
    assert intake(tmp_path, request).exit_code == 0


@pytest.mark.parametrize("route", ["dispatch-reply", "person-only", "none"])
def test_the_three_reply_routes_are_accepted(tmp_path, route):
    request = make_request(
        tmp_path, origin={"kind": "coordinator", "reply_route": route}
    )
    assert contract.validate_request(request) == []


def test_an_unknown_reply_route_or_a_relative_preflight_ref_is_refused(tmp_path):
    assert contract.validate_request(
        make_request(tmp_path, origin={"kind": "coordinator", "reply_route": "email"})
    )
    assert contract.validate_request(
        make_request(tmp_path, preflight_ref="record.json")
    )


def test_the_result_echoes_the_origin_with_its_reply_route(tmp_path):
    origin = {"kind": "coordinator", "reply_route": "person-only"}
    code, result = write(tmp_path, make_request(tmp_path, config="v0", origin=origin))
    assert code == 0 and result["origin"] == origin


# ---- F1: intake starts the run clock ----


def test_intake_writes_intake_start_into_run_clock_json_in_the_output_folder(tmp_path):
    request = make_request(tmp_path, config="quick-t3")
    assert intake(tmp_path, request).exit_code == 0
    clock = json.loads((Path(request["output_dir"]) / "run-clock.json").read_text())
    assert set(clock) == {"intake_start"}
    assert clock["intake_start"].endswith("Z") and contract._is_utc(
        clock["intake_start"]
    )


def test_a_new_intake_starts_a_new_clock(tmp_path):
    request = make_request(tmp_path)
    run = Path(request["output_dir"])
    run.mkdir()
    (run / "run-clock.json").write_text(
        json.dumps(
            {
                "intake_start": "2020-01-01T00:00:00Z",
                "first_call_reserved": "2020-01-01T00:00:09Z",
            }
        )
    )
    assert intake(tmp_path, request).exit_code == 0
    clock = json.loads((run / "run-clock.json").read_text())
    assert (
        set(clock) == {"intake_start"}
        and clock["intake_start"] != "2020-01-01T00:00:00Z"
    )


def test_a_symlinked_run_clock_is_refused_before_anything_is_written(tmp_path):
    target = tmp_path / "elsewhere.txt"
    target.write_text("untouched", encoding="utf-8")
    run = tmp_path / "run"
    run.mkdir()
    (run / "run-clock.json").symlink_to(target)
    assert intake(tmp_path, make_request(tmp_path)).exit_code == 2
    assert target.read_text(encoding="utf-8") == "untouched"


def test_an_invalid_request_writes_no_clock(tmp_path):
    request = make_request(tmp_path, config="deep", depth="quick")
    assert intake(tmp_path, request).exit_code == 2
    assert not (Path(request["output_dir"]) / "run-clock.json").exists()


# ---- N3 of the refresh: intake keeps accepting what `asks decide build` writes ----


def test_intake_accepts_the_request_that_asks_decide_build_writes(tmp_path):
    row_ = {
        "ask_id": "ask1:A:rec:a#0",
        "status": "open",
        "kind": "dispatch",
        "dispatch": "ctx_aaaa",
        "worktree": "issue-989",
        "question": "Which store should hold the cache?",
    }
    classified = {
        "event": "classified",
        "ask_id": row_["ask_id"],
        "category": "open-decision",
        "complexity": "standard",
        "taxonomy_version": "ask-format/1",
        "fields": {
            "question": "Which store should hold the cache?",
            "options": [
                {"label": "memory", "effect": "fast, lost on restart"},
                {"label": "disk", "effect": "slower, kept"},
            ],
            "multi_select": False,
            "quality": [],
        },
    }
    request = dd.build_request(
        row_,
        classified,
        run_id="20261223T100000Z-a1b2",
        output_dir=str(tmp_path / "run"),
        worktree="/work/issue-989",
    )
    assert request["origin"]["kind"] == "ask-ledger"
    assert request["origin"]["worktree"] == "/work/issue-989"
    assert request["config"] == "standard"
    for number, config in enumerate(("standard", "v0")):  # an older folder says v0
        folder = tmp_path / f"run{number}"
        sent = {**request, "config": config, "output_dir": str(folder / "run")}
        folder.mkdir()
        assert contract.validate_request(sent) == []
        assert intake(folder, sent).exit_code == 0
