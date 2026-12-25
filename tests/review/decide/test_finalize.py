"""`superclaude review decide finalize` and `write_result`: strict rows, exit codes, atomic write."""

from __future__ import annotations

import copy
import json
import os

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review.decide import contract

STARTED = "2026-12-17T10:00:00Z"
FINISHED = "2026-12-17T10:00:05Z"
MODELS = "/tmp/decide-synthetic/models.jsonl"


def make_request(out_dir, **over):
    request = {
        "schema": "decide-request/1",
        "run_id": "20261217T100000Z-synthetic",
        "output_dir": str(out_dir),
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


def two_decisions(out_dir, **over):
    request = make_request(out_dir, **over)
    second = copy.deepcopy(request["decisions"][0])
    second["id"] = "d2"
    request["decisions"].append(second)
    return request


def row(**over):
    base = {
        "id": "d1",
        "pick_option_id": "o1",
        "pick_text": "Paint it red.",
        "confidence_level": "moderate",
        "rationale": "Red is cheaper and the synthetic goals favour cost.",
    }
    base.update(over)
    return base


def write(tmp_path, request, rows):
    return contract.write_result(
        tmp_path / "result.json", request, rows, MODELS, STARTED, FINISHED
    )


def load(tmp_path):
    return json.loads((tmp_path / "result.json").read_text())


def test_ready_exit_0(tmp_path):
    assert write(tmp_path, make_request(tmp_path), [row()]) == 0
    result = load(tmp_path)
    assert result["state"] == "READY" and result["exit_code"] == 0
    assert "reason" not in result
    assert result["decisions"] == [
        {
            "id": "d1",
            "class": "OPEN",
            "status": "ok",
            "pick_option_id": "o1",
            "pick_text": "Paint it red.",
            "confidence_level": "moderate",
            "rationale": "Red is cheaper and the synthetic goals favour cost.",
        }
    ]
    assert result["models_path"] == MODELS
    assert (result["started_at"], result["finished_at"]) == (STARTED, FINISHED)
    assert result["pack_path"] is None and result["blocked_ids"] == []


def test_calls_record_used_cap_and_by_stage(tmp_path):
    write(tmp_path, make_request(tmp_path, call_cap=7), [row()])
    assert load(tmp_path)["calls"] == {"used": 1, "cap": 7, "by_stage": {"v0": 1}}


def test_partial_exit_20_one_failed_row_among_two(tmp_path):
    request = two_decisions(tmp_path)
    assert write(tmp_path, request, [row(), row(id="d2", pick_option_id="o9")]) == 20
    result = load(tmp_path)
    assert result["state"] == "PARTIAL" and result["exit_code"] == 20
    assert result["decisions"][0]["status"] == "ok"
    failed = result["decisions"][1]
    assert failed["status"] == "failed" and failed["class"] == "OPEN"
    assert failed["pick_option_id"] is None and failed["pick_text"] == ""
    assert failed["rationale"] == "option id not in the request"
    assert "d2" in result["reason"] and "1 of 2" in result["reason"]


def test_partial_for_a_one_row_request_whose_only_row_failed(tmp_path):
    assert write(tmp_path, make_request(tmp_path), [row(pick_option_id=None)]) == 20
    result = load(tmp_path)
    assert result["state"] == "PARTIAL"
    assert [r["status"] for r in result["decisions"]] == ["failed"]
    assert not any(r["status"] == "ok" for r in result["decisions"])


def test_empty_exit_21_with_zero_calls_and_no_reply_needed(tmp_path):
    request = make_request(tmp_path, decisions=[])
    assert write(tmp_path, request, None) == 21
    result = load(tmp_path)
    assert result["state"] == "EMPTY" and result["exit_code"] == 21
    assert result["decisions"] == []
    assert result["calls"]["used"] == 0 and result["calls"]["by_stage"] == {"v0": 0}
    assert result["reason"]


def test_wrong_schema_exit_22_and_nothing_written(tmp_path):
    request = make_request(tmp_path, schema="decide-request/2")
    assert write(tmp_path, request, [row()]) == 22
    assert not (tmp_path / "result.json").exists()


@pytest.mark.parametrize("field", contract.FORBIDDEN_FIELDS)
def test_forbidden_field_exit_2(tmp_path, field):
    assert write(tmp_path, make_request(tmp_path, **{field: "x"}), [row()]) == 2
    request = make_request(tmp_path)
    request["decisions"][0][field] = "x"
    assert write(tmp_path, request, [row()]) == 2
    assert not (tmp_path / "result.json").exists()


def test_missing_key_and_call_cap_zero_exit_2(tmp_path):
    request = make_request(tmp_path)
    del request["run_id"]
    assert write(tmp_path, request, [row()]) == 2
    assert write(tmp_path, make_request(tmp_path, call_cap=0), [row()]) == 2
    assert write(tmp_path, "not a dict", [row()]) == 2
    assert not (tmp_path / "result.json").exists()


def test_existing_result_json_is_a_collision_exit_2_and_untouched(tmp_path):
    (tmp_path / "result.json").write_text("keep me", encoding="utf-8")
    assert write(tmp_path, make_request(tmp_path), [row()]) == 2
    assert (tmp_path / "result.json").read_text() == "keep me"
    assert write(tmp_path, make_request(tmp_path, decisions=[]), None) == 2


def test_bad_times_exit_2(tmp_path):
    out = contract.write_result(
        tmp_path / "result.json",
        make_request(tmp_path),
        [row()],
        MODELS,
        "now",
        FINISHED,
    )
    assert out == 2 and not (tmp_path / "result.json").exists()


def test_oversized_rationale_fails_the_row_and_is_not_truncated(tmp_path):
    assert write(tmp_path, make_request(tmp_path), [row(rationale="word " * 151)]) == 20
    failed = load(tmp_path)["decisions"][0]
    assert failed["status"] == "failed"
    assert "over 150 words" in failed["rationale"] and "151" in failed["rationale"]
    assert (
        write(
            tmp_path / "ok",
            make_request(tmp_path / "ok"),
            [row(rationale="word " * 150)],
        )
        == 0
    )


def test_null_pick_is_a_failed_row_with_that_cause(tmp_path):
    write(tmp_path, make_request(tmp_path), [row(pick_option_id=None)])
    failed = load(tmp_path)["decisions"][0]
    assert failed["status"] == "failed" and failed["rationale"] == "null pick"


def test_null_pick_is_fine_when_the_request_gave_no_options(tmp_path):
    request = make_request(tmp_path)
    del request["decisions"][0]["options"]
    assert write(tmp_path, request, [row(pick_option_id=None)]) == 0
    assert (
        write(
            tmp_path / "b",
            make_request(tmp_path / "b", decisions=request["decisions"]),
            [row(pick_option_id="o1")],
        )
        == 20
    )


@pytest.mark.parametrize(
    "rows,cause",
    [
        ([], "missing decision id"),
        ([row(), row()], "duplicate decision id"),
        ([row(pick_option_id="zzz")], "option id not in the request"),
        ([row(confidence_level="certain")], "confidence_level"),
        ([row(confidence_level=None)], "confidence_level"),
        ([row(rationale=7)], "rationale must be a string"),
        (
            [{"id": "d1", "pick_text": "x", "rationale": "x"}],
            "missing key: pick_option_id",
        ),
        ([row(status="BLOCKED")], "status must be ok or absent"),
        (["junk"], "missing decision id"),
        (None, contract.BAD_REPLY),
    ],
)
def test_strict_row_causes_nothing_repaired(tmp_path, rows, cause):
    assert write(tmp_path, make_request(tmp_path), rows) == 20
    failed = load(tmp_path)["decisions"][0]
    assert failed["status"] == "failed"
    assert cause in failed["rationale"]
    assert failed["pick_option_id"] is None and failed["pick_text"] == ""


def test_extra_decision_id_makes_the_run_partial_without_a_new_row(tmp_path):
    assert write(tmp_path, make_request(tmp_path), [row(), row(id="zz")]) == 20
    result = load(tmp_path)
    assert [r["id"] for r in result["decisions"]] == ["d1"]
    assert result["decisions"][0]["status"] == "ok"
    assert "extra decision id: zz" in result["reason"]


def test_ok_row_without_confidence_level_is_kept_without_one(tmp_path):
    reply = row()
    del reply["confidence_level"]
    assert write(tmp_path, make_request(tmp_path), [reply]) == 0
    assert "confidence_level" not in load(tmp_path)["decisions"][0]


def test_model_supplied_class_is_not_trusted(tmp_path):
    write(tmp_path, make_request(tmp_path), [row(**{"class": "DECIDED"})])
    assert load(tmp_path)["decisions"][0]["class"] == "OPEN"


def test_dry_run_writes_nothing_and_prints_the_code(tmp_path, capsys):
    request = make_request(tmp_path / "never-created")
    code = contract.write_result(
        tmp_path / "never-created" / "result.json",
        request,
        [row(pick_option_id=None)],
        MODELS,
        STARTED,
        FINISHED,
        dry_run=True,
    )
    assert code == 20
    assert "would exit 20" in capsys.readouterr().out
    assert list(tmp_path.iterdir()) == []


def test_dry_run_reports_usage_codes_too(tmp_path, capsys):
    code = contract.write_result(
        tmp_path / "result.json",
        make_request(tmp_path, pick="x"),
        [row()],
        MODELS,
        STARTED,
        FINISHED,
        dry_run=True,
    )
    assert code == 2 and "would exit 2" in capsys.readouterr().out
    assert list(tmp_path.iterdir()) == []


def test_replay_gives_byte_identical_result_json(tmp_path):
    request_a = make_request(tmp_path / "a", origin={"kind": "eval"})
    request_b = make_request(tmp_path / "b", origin={"kind": "eval"})
    rows = [row(), row(id="d2", rationale="word " * 151)]
    for req in (request_a, request_b):
        second = copy.deepcopy(req["decisions"][0])
        second["id"] = "d2"
        req["decisions"].append(second)
    a, b = tmp_path / "a" / "result.json", tmp_path / "b" / "result.json"
    for path, req in ((a, request_a), (b, request_b)):
        assert (
            contract.write_result(
                path, req, copy.deepcopy(rows), MODELS, STARTED, FINISHED
            )
            == 20
        )
    # only output_dir differs between the two requests and it is not echoed
    assert a.read_bytes() == b.read_bytes()


def test_mutations_change_the_outcome_as_the_rules_say(tmp_path):
    def outcome(name, mutate, rows=None):
        folder = tmp_path / name
        request = make_request(folder)
        mutate(request)
        path = folder / "result.json"
        code = contract.write_result(
            path, request, [row()] if rows is None else rows, MODELS, STARTED, FINISHED
        )
        return code, path.exists()

    assert outcome("base", lambda r: None) == (0, True)
    for key in ("schema", "run_id", "output_dir", "repo", "decisions"):
        code, written = outcome(f"miss-{key}", lambda r, k=key: r.pop(k))
        assert code == 2 and not written
    assert outcome("schema", lambda r: r.update(schema="decide-request/9")) == (
        22,
        False,
    )
    assert outcome("forbidden", lambda r: r.update(recommendation="o1")) == (2, False)
    assert outcome("forbidden-row", lambda r: r["decisions"][0].update(pick="o1")) == (
        2,
        False,
    )
    # one changed option id: the reply's pick is no longer an option, so the row fails
    assert outcome(
        "opt", lambda r: r["decisions"][0]["options"][0].update(id="o7")
    ) == (20, True)
    # one changed decision id: the reply row now has an unknown id and the real one is missing
    assert outcome("id", lambda r: r["decisions"][0].update(id="d7")) == (20, True)
    assert outcome("cap", lambda r: r.update(call_cap=0)) == (2, False)
    assert outcome("depth", lambda r: r.update(depth="x")) == (2, False)


def test_writer_failure_exits_1_and_leaves_no_partial_file(tmp_path, monkeypatch):
    def boom(src, dst):
        raise OSError("disk full")

    monkeypatch.setattr(os, "replace", boom)
    assert write(tmp_path, make_request(tmp_path), [row()]) == 1
    assert list(tmp_path.iterdir()) == []


def test_patched_writer_failure_exits_1(tmp_path, monkeypatch):
    def boom(path, text):
        raise OSError("no write")

    monkeypatch.setattr(contract, "_write_atomic", boom)
    assert write(tmp_path, make_request(tmp_path), [row()]) == 1
    assert not (tmp_path / "result.json").exists()


def test_unwritable_output_dir_exits_1(tmp_path):
    blocker = tmp_path / "file"
    blocker.write_text("x", encoding="utf-8")
    out = contract.write_result(
        blocker / "sub" / "result.json",
        make_request(tmp_path),
        [row()],
        MODELS,
        STARTED,
        FINISHED,
    )
    assert out == 1


# ---- through the wired CLI command ----


def finalize(tmp_path, request, reply_text, *extra):
    req, rows = tmp_path / "request.json", tmp_path / "rows.json"
    req.write_text(json.dumps(request), encoding="utf-8")
    if reply_text is not None:
        rows.write_text(reply_text, encoding="utf-8")
    return CliRunner().invoke(
        main,
        [
            "review",
            "decide",
            "finalize",
            "--request",
            str(req),
            "--rows",
            str(rows),
            "--models",
            MODELS,
            *extra,
        ],
    )


def test_finalize_cli_ready_writes_result_json(tmp_path):
    out_dir = tmp_path / "run"
    reply = json.dumps({"decisions": [row()]})
    out = finalize(
        tmp_path,
        make_request(out_dir),
        reply,
        "--started",
        STARTED,
        "--finished",
        FINISHED,
    )
    assert out.exit_code == 0 and "READY exit=0" in out.output
    result = json.loads((out_dir / "result.json").read_text())
    assert result["state"] == "READY" and result["started_at"] == STARTED
    assert result["finished_at"] == FINISHED and result["models_path"] == MODELS
    again = finalize(tmp_path, make_request(out_dir), reply)
    assert again.exit_code == 2 and "already exists" in again.output


def test_finalize_cli_partial_on_unparseable_reply(tmp_path):
    out_dir = tmp_path / "run"
    out = finalize(tmp_path, make_request(out_dir), "this is not json")
    assert out.exit_code == 20
    failed = json.loads((out_dir / "result.json").read_text())["decisions"][0]
    assert failed["status"] == "failed" and contract.BAD_REPLY in failed["rationale"]


def test_finalize_cli_reply_with_duplicate_keys_fails_the_rows(tmp_path):
    out_dir = tmp_path / "run"
    dup = '{"decisions": [{"id": "d1", "id": "d1"}]}'
    assert finalize(tmp_path, make_request(out_dir), dup).exit_code == 20


def test_finalize_cli_dry_run_writes_nothing(tmp_path):
    out_dir = tmp_path / "run"
    out = finalize(
        tmp_path, make_request(out_dir), json.dumps({"decisions": [row()]}), "--dry-run"
    )
    assert out.exit_code == 0 and "would exit 0" in out.output
    assert not out_dir.exists()


def test_finalize_cli_empty_request_needs_no_reply_file(tmp_path):
    out_dir = tmp_path / "run"
    out = finalize(tmp_path, make_request(out_dir, decisions=[]), None)
    assert out.exit_code == 21
    assert json.loads((out_dir / "result.json").read_text())["calls"]["used"] == 0


def test_finalize_cli_usage_errors_exit_2(tmp_path):
    out_dir = tmp_path / "run"
    assert (
        finalize(tmp_path, make_request(out_dir), None).exit_code == 2
    )  # no rows file
    assert finalize(tmp_path, make_request(out_dir, pick="o1"), "{}").exit_code == 2
    assert finalize(tmp_path, make_request(out_dir, schema="x/1"), "{}").exit_code == 22
    bad_time = finalize(tmp_path, make_request(out_dir), "{}", "--started", "yesterday")
    assert bad_time.exit_code == 2
    assert CliRunner().invoke(main, ["review", "decide", "finalize"]).exit_code == 2


def test_finalize_refuses_a_symlinked_models_log_and_writes_nothing(tmp_path):
    """The model wrote models.jsonl with a tool that follows links; finalize repeats the check."""
    target = tmp_path / "elsewhere.txt"
    target.write_text("untouched", encoding="utf-8")
    run = tmp_path / "run"
    run.mkdir()
    (run / "models.jsonl").symlink_to(target)
    request, rows = tmp_path / "request.json", tmp_path / "rows.json"
    request.write_text(json.dumps(make_request(run)), encoding="utf-8")
    rows.write_text(json.dumps({"decisions": [row()]}), encoding="utf-8")
    out = CliRunner().invoke(
        main,
        ["review", "decide", "finalize", "--request", str(request), "--rows", str(rows),
         "--models", str(run / "models.jsonl")],
    )  # fmt: skip
    assert out.exit_code == 2 and "refusing to write through a symlink" in out.output
    assert not (run / "result.json").exists()
    assert target.read_text(encoding="utf-8") == "untouched"


@pytest.mark.parametrize("count", [150, 151])
def test_finalize_cli_cuts_a_long_rationale_and_marks_the_cut(tmp_path, count):
    out_dir = tmp_path / "run"
    words = [f"w{i}" for i in range(count)]
    reply = json.dumps({"decisions": [row(rationale=" ".join(words))]})
    out = finalize(tmp_path, make_request(out_dir), reply)
    assert out.exit_code == 0, out.output
    (decision,) = json.loads((out_dir / "result.json").read_text())["decisions"]
    want = words if count == 150 else [*words[:149], "[cut]"]
    assert decision["rationale"] == " ".join(want)
