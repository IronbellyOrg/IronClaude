"""`superclaude review decide intake`: strict request checks and the version guard."""

from __future__ import annotations

import json

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review.decide import contract

FORBIDDEN = (
    "recommendation",
    "pick",
    "classification",
    "prior_verdict",
    "answer",
    "owner_answer",
    "human_answer",
)


DEFAULT_OUTPUT_DIR = "/tmp/decide-synthetic/run"


def make_request(**over):
    request = {
        "schema": "decide-request/1",
        "run_id": "20261217T100000Z-synthetic",
        "output_dir": DEFAULT_OUTPUT_DIR,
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


def intake(tmp_path, request, *extra, raw=None):
    # intake writes run-clock.json into the output folder. The default one is shared by
    # every run on the machine, so a test that keeps it gets a folder of its own.
    if isinstance(request, dict) and request.get("output_dir") == DEFAULT_OUTPUT_DIR:
        request = {**request, "output_dir": str(tmp_path / "default-output")}
    path = tmp_path / "request.json"
    path.write_text(raw if raw is not None else json.dumps(request), encoding="utf-8")
    return CliRunner().invoke(
        main, ["review", "decide", "intake", "--request", str(path), *extra]
    )


def test_valid_request_exits_0_through_the_cli(tmp_path):
    out = intake(tmp_path, make_request())
    assert out.exit_code == 0
    assert "ok decisions=1" in out.output


def test_empty_decisions_pass_intake(tmp_path):
    assert intake(tmp_path, make_request(decisions=[])).exit_code == 0


def test_the_default_output_folder_is_under_the_test_s_tmp_path(tmp_path):
    assert intake(tmp_path, make_request()).exit_code == 0
    assert (tmp_path / "default-output" / "run-clock.json").is_file()


@pytest.mark.parametrize("planted", ["", "request.json", "models.jsonl", "result.json"])
def test_a_symlinked_output_folder_or_run_file_exits_2_before_anything_is_written(
    tmp_path, planted
):
    """The skill writes request.json and models.jsonl in the request-named folder with a tool
    that follows links, so intake refuses a link at the folder or at one of its run files."""
    target = tmp_path / "elsewhere.txt"
    target.write_text("untouched", encoding="utf-8")
    run = tmp_path / "run"
    if planted:
        run.mkdir()
        (run / planted).symlink_to(target)
        out_dir = run
    else:
        run.symlink_to(tmp_path)  # the folder itself is a link
        out_dir = run
    out = intake(tmp_path, make_request(output_dir=str(out_dir)))
    assert out.exit_code == 2
    assert "refusing to write through a symlink" in out.output
    assert target.read_text(encoding="utf-8") == "untouched"


@pytest.mark.parametrize("suffix", ["/", "/.", "//", "/./"])
def test_a_symlinked_output_folder_is_refused_with_a_trailing_slash_or_dot(
    tmp_path, suffix
):
    """`os.path.islink("link/")` is false, so the path is checked component by component."""
    real = tmp_path / "real"
    real.mkdir()
    (tmp_path / "link").symlink_to(real)
    out = intake(tmp_path, make_request(output_dir=str(tmp_path / "link") + suffix))
    assert out.exit_code == 2
    assert "refusing to write through a symlink" in out.output


@pytest.mark.parametrize("tail", ["run", "run/", "run/sub"])
def test_a_symlink_in_a_parent_of_the_output_folder_is_refused(tmp_path, tail):
    real = tmp_path / "real"
    (real / "run" / "sub").mkdir(parents=True)
    (tmp_path / "parent").symlink_to(real)
    out = intake(tmp_path, make_request(output_dir=str(tmp_path / "parent" / tail)))
    assert out.exit_code == 2
    assert "refusing to write through a symlink" in out.output


def test_a_dotdot_component_in_the_output_folder_is_refused(tmp_path):
    (tmp_path / "a").mkdir()
    out = intake(tmp_path, make_request(output_dir=str(tmp_path / "a" / ".." / "run")))
    assert out.exit_code == 2
    assert "refusing to write through a symlink" in out.output


def test_a_real_output_folder_with_ordinary_files_still_passes(tmp_path):
    run = tmp_path / "run"
    run.mkdir()
    (run / "models.jsonl").write_text(
        "{}\n", encoding="utf-8"
    )  # a regular file is fine
    assert intake(tmp_path, make_request(output_dir=str(run))).exit_code == 0


@pytest.mark.parametrize("field", FORBIDDEN)
def test_forbidden_field_at_top_level_exits_2(tmp_path, field):
    out = intake(tmp_path, make_request(**{field: "x"}))
    assert out.exit_code == 2
    assert field in out.output


@pytest.mark.parametrize("field", FORBIDDEN)
def test_forbidden_field_in_a_decision_row_exits_2(tmp_path, field):
    request = make_request()
    request["decisions"][0][field] = "x"
    out = intake(tmp_path, request)
    assert out.exit_code == 2
    assert field in out.output


@pytest.mark.parametrize("key", ["schema", "run_id", "output_dir", "repo", "decisions"])
def test_missing_required_key_exits_2(tmp_path, key):
    request = make_request()
    del request[key]
    out = intake(tmp_path, request)
    assert out.exit_code == 2
    assert key in out.output


@pytest.mark.parametrize("cap", [0, -3])
def test_call_cap_below_one_exits_2(tmp_path, cap):
    out = intake(tmp_path, make_request(call_cap=cap))
    assert out.exit_code == 2
    assert "call_cap" in out.output
    assert intake(tmp_path, make_request(call_cap=1)).exit_code == 0


def test_bad_depth_exits_2(tmp_path):
    assert intake(tmp_path, make_request(depth="medium")).exit_code == 2


def test_wrong_schema_exits_22(tmp_path):
    assert intake(tmp_path, make_request(schema="decide-request/2")).exit_code == 22
    assert intake(tmp_path, make_request(schema="other/1")).exit_code == 22


def test_expect_version_match_passes_and_mismatch_exits_22_naming_both(tmp_path):
    assert intake(tmp_path, make_request(), "--expect-version", "1").exit_code == 0
    out = intake(tmp_path, make_request(), "--expect-version", "2")
    assert out.exit_code == 22
    assert "expected 2" in out.output
    assert f"is {contract.SCHEMA_VERSION}" in out.output


def test_version_guard_runs_before_request_checks(tmp_path):
    out = intake(tmp_path, make_request(pick="x"), "--expect-version", "9")
    assert out.exit_code == 22


def test_expect_version_must_be_a_number(tmp_path):
    assert intake(tmp_path, make_request(), "--expect-version", "one").exit_code == 2


def test_unreadable_or_invalid_request_exits_2(tmp_path):
    assert intake(tmp_path, None, raw="{not json").exit_code == 2
    assert intake(tmp_path, None, raw="[]").exit_code == 2
    missing = CliRunner().invoke(
        main,
        ["review", "decide", "intake", "--request", str(tmp_path / "nope.json")],
    )
    assert missing.exit_code == 2


def test_duplicate_json_keys_are_rejected(tmp_path):
    raw = '{"schema": "decide-request/1", "pick": "a", "pick": "b"}'
    assert intake(tmp_path, None, raw=raw).exit_code == 2


def test_missing_request_option_exits_2():
    out = CliRunner().invoke(main, ["review", "decide", "intake"])
    assert out.exit_code == 2


def test_intake_main_called_directly_exits_via_systemexit(tmp_path):
    path = tmp_path / "r.json"
    path.write_text(json.dumps(make_request(pick="x")), encoding="utf-8")
    with pytest.raises(SystemExit) as info:
        contract.intake_main(["--request", str(path)])
    assert info.value.code == 2
