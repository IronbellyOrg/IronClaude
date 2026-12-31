"""`review identity record|check`, and the records `--stage published` requires."""

from __future__ import annotations

import json

import pytest
from click.testing import CliRunner
from test_review_manifest_identity import (  # the panel-run fixtures
    SEATS,
    answered,
    close,
    dispatched,
    init,
    manifest_run,
    proxy_log,  # noqa: F401 (autouse fixture)
    record,
)

from superclaude.cli.main import main
from superclaude.cli.review import identity as idn
from superclaude.cli.review import manifest as mf
from superclaude.cli.review import panel as pnl


def identity(*args):
    return CliRunner().invoke(main, ["review", "identity", *args])


def older(out, rid="r1", agent="ag1", short="sonnet", step="reflect-pre", n=1, *extra):
    args = [
        "record", "--out", str(out), "--run-id", "run:1", "--step", step,
        "--round", str(n), "--reviewer-id", rid,
    ]  # fmt: skip
    if agent:
        args += ["--agent-id", agent]
    if short:
        args += ["--requested", short]
    return identity(*args, *extra)


def check(out, *extra, run_id="run:1"):
    res = identity("check", "--out", str(out), "--run-id", run_id, *extra)
    return res, json.loads(res.output)


def rows(out):
    return idn.read_rows(out, "run:1")


def test_record_writes_one_row_per_older_list_reviewer(tmp_path, proxy_log):  # noqa: F811
    answered(proxy_log, "ag1", "claude-sonnet-5-6")
    assert older(tmp_path).exit_code == 0
    assert older(tmp_path, "r2", "ag2", "haiku").exit_code == 0
    first, second = rows(tmp_path)
    assert first["model"]["resolved"] == first["model"]["launch"] == "sonnet"
    assert first["call_evidence"]["status"] == "served"
    assert first["model_identity"]["fallback_used"] == "no"  # a chosen older list
    assert second["call_evidence"]["status"] == "unknown"


def test_a_replaced_panel_is_stored_and_is_a_backup(tmp_path, proxy_log):  # noqa: F811
    answered(proxy_log, "ag1", "claude-sonnet-5-6")
    res = older(
        tmp_path, "r1", "ag1", "sonnet", "reflect-pre", 1,
        "--replaced-panel", "agent_file_missing",
    )  # fmt: skip
    assert res.exit_code == 0, res.output
    (row,) = rows(tmp_path)
    assert row["context"] == {"replaced_panel": "agent_file_missing"}
    assert row["model_identity"]["fallback_used"] == "yes"
    bad = older(
        tmp_path, "r2", "ag2", "sonnet", "reflect-pre", 1, "--replaced-panel", "x"
    )
    assert bad.exit_code == 2


def test_record_takes_the_requested_model_from_a_resolution(tmp_path, proxy_log):  # noqa: F811
    resolution = tmp_path / "resolution.json"
    resolution.write_text(
        json.dumps(
            {
                "environment": "gateway",
                "reviewers": [
                    {
                        "reviewer_id": "t5b-1",
                        "model": "gpt-6.1-sol",
                        "launch_route": {"kind": "agent", "name": "reflect-reviewer-x"},
                    }
                ],
            }
        )
    )
    answered(proxy_log, "ag1", "gpt-6.1-sol")
    args = ("t5b-1", "ag1", None, "document-loop", 1, "--resolution", str(resolution))
    assert older(tmp_path, *args).exit_code == 0
    (row,) = rows(tmp_path)
    assert row["model"] == {
        "resolved": "gpt-6.1-sol",
        "launch": "reflect-reviewer-x",
        "observed": None,
    }
    unknown = older(
        tmp_path, "typo", "ag2", None, "document-loop", 1,
        "--resolution", str(resolution),
    )  # fmt: skip
    assert unknown.exit_code == 1 and "not a reviewer" in unknown.output
    both = older(
        tmp_path, "t5b-1", "ag1", "sonnet", "document-loop", 1,
        "--resolution", str(resolution),
    )  # fmt: skip
    assert both.exit_code == 2


def test_two_document_loop_rounds_get_two_rows(tmp_path):
    for n in (1, 2):
        assert (
            older(tmp_path, "r1", f"ag{n}", "sonnet", "document-loop", n).exit_code == 0
        )
    assert len({r["record_id"] for r in rows(tmp_path)}) == 2


def test_a_reask_is_attempt_two_and_adds_no_manifest_attempt(tmp_path, proxy_log):  # noqa: F811
    dispatched(tmp_path)
    assert record(tmp_path, "t5a-1", "ag1").exit_code == 0
    before = (tmp_path / "panel/manifest.json").read_text()
    res = older(
        tmp_path, "t5a-1", "ag2", None, "reflect-pre", 1,
        "--resolution", str(tmp_path / "panel/resolution.json"), "--reask",
    )  # fmt: skip
    assert res.exit_code == 0, res.output
    assert (tmp_path / "panel/manifest.json").read_text() == before
    reask = rows(tmp_path)[-1]
    assert reask["model_identity"]["attempt"] == 2
    assert reask["context"] == {"purpose": "reask"}
    assert len({r["reviewer_id"] for r in rows(tmp_path)}) == 1


def test_a_repeat_adds_no_row_and_another_agent_id_is_refused(tmp_path):
    assert older(tmp_path).exit_code == 0
    again = older(tmp_path)
    assert again.exit_code == 0 and json.loads(again.output)["result"] == "noop"
    other = older(tmp_path, "r1", "ag9")
    assert other.exit_code == 1 and "another agent id" in other.output
    shared = older(tmp_path, "r2", "ag1")
    assert shared.exit_code == 1 and "already belongs" in shared.output
    assert len(rows(tmp_path)) == 1


def test_a_failed_start_without_an_agent_id_records_unknown_and_its_reason(tmp_path):
    res = older(
        tmp_path, "r1", None, "sonnet", "reflect-pre", 1,
        "--failure-reason", "agent_type_not_found",
    )  # fmt: skip
    assert res.exit_code == 0, res.output
    (row,) = rows(tmp_path)
    assert row["call_evidence"]["status"] == "unknown"
    assert row["model_identity"]["agent_id"] is None
    res, out = check(tmp_path, "--failed", "r1")
    assert res.exit_code == 0 and out["ok"]


def test_the_failure_reason_is_stored_and_reported(tmp_path):
    res = older(
        tmp_path, "r1", None, "sonnet", "reflect-pre", 1,
        "--failure-reason", "agent_type_not_found",
    )  # fmt: skip
    assert res.exit_code == 0, res.output
    (row,) = rows(tmp_path)
    assert row["context"] == {"failure_reason": "agent_type_not_found"}
    _, out = check(tmp_path, "--failed", "r1")
    assert [r["reason"] for r in out["records"]] == ["agent_type_not_found"]


def test_check_passes_a_complete_panel_run_and_counts_models(tmp_path, proxy_log):  # noqa: F811
    dispatched(tmp_path)
    for n, (rid, (model, _)) in enumerate(SEATS.items()):
        answered(proxy_log, f"ag{n}", model)
        assert record(tmp_path, rid, f"ag{n}").exit_code == 0
    assert close(tmp_path).exit_code == 0
    res, out = check(
        tmp_path, "--agent-id", "ag0", "--agent-id", "ag1", "--agent-id", "ag2"
    )
    assert res.exit_code == 0, res.output
    assert (out["distinct_requested"], out["distinct_served"]) == (3, 3)
    assert [r["reviewer_id"] for r in out["records"]] == list(SEATS)


def test_check_fails_for_a_refused_collected(tmp_path):
    dispatched(tmp_path)
    assert record(tmp_path, "t5a-1", "ag1").exit_code == 0
    res, out = check(tmp_path, "--agent-id", "ag1")
    assert res.exit_code == 1
    text = json.dumps(out["gaps"])
    assert "no recorded attempt for reviewer t5b-1" in text
    assert "the collected stage is not closed" in text
    assert "superclaude review manifest advance --out" in text


def test_check_fails_for_a_missing_row_and_names_the_repair(tmp_path):
    dispatched(tmp_path)
    for n, rid in enumerate(SEATS):
        assert record(tmp_path, rid, f"ag{n}").exit_code == 0
    assert close(tmp_path).exit_code == 0
    for path in idn.telemetry_dir(tmp_path).rglob("*.jsonl"):
        path.unlink()
    res, out = check(tmp_path)
    assert res.exit_code == 1
    assert "no usage-log row for reviewer t5a-1" in out["gaps"][0]["what"]
    assert "--reviewer-id t5a-1 --attempt-id 1" in out["gaps"][0]["repair"]


def test_check_fails_for_a_missing_older_list_record(tmp_path):
    assert older(tmp_path).exit_code == 0
    res, out = check(tmp_path, "--agent-id", "ag1", "--agent-id", "ag2")
    assert res.exit_code == 1
    assert [g["what"] for g in out["gaps"]] == ["no record for agent id ag2"]
    assert "identity record" in out["gaps"][0]["repair"]
    res, out = check(tmp_path, "--failed", "r9")
    assert res.exit_code == 1 and "failed reviewer r9" in out["gaps"][0]["what"]


def test_a_manifest_of_another_run_counts_as_none(tmp_path):
    dispatched(tmp_path)
    for n, rid in enumerate(SEATS):
        assert record(tmp_path, rid, f"ag{n}").exit_code == 0
    assert close(tmp_path).exit_code == 0
    res, out = check(tmp_path, "--agent-id", "ag0", run_id="run:2")
    assert res.exit_code == 1 and out["records"] == []


def test_a_second_runs_new_agent_id_has_no_record(tmp_path):
    dispatched(tmp_path)
    for n, rid in enumerate(SEATS):
        assert record(tmp_path, rid, f"ag{n}").exit_code == 0
    assert close(tmp_path).exit_code == 0
    res, out = check(tmp_path, "--agent-id", "new-agent")
    assert res.exit_code == 1
    assert [g["what"] for g in out["gaps"]] == ["no record for agent id new-agent"]


def test_check_takes_a_result_file(tmp_path):
    contract = tmp_path / "return-contract.yaml"
    contract.write_text("status: partial\ndegraded_components: [t2_floor_unmet]\n")
    assert older(tmp_path).exit_code == 0
    res, _ = check(tmp_path, "--contract", str(contract))
    assert res.exit_code == 0, res.output


def validated_panel_run(out):
    """A panel manifest in state `validated` whose three reviewers have records."""
    dispatched(out)
    for n, rid in enumerate(SEATS):
        assert record(out, rid, f"ag{n}").exit_code == 0
    for stage in mf.STATES[mf.STATES.index("collected") : -1]:
        res = manifest_run("advance", "--out", str(out), "--stage", stage)
        assert res.exit_code == 0, res.output
    for name in ("REPORT.md.draft", "return-contract.yaml", "audit.log"):
        (out / name).write_text("status: success\n")


@pytest.mark.parametrize("branch", ["draft", "hashes", "staging"])
def test_a_publish_with_a_missing_record_writes_no_final_file(tmp_path, branch):
    validated_panel_run(tmp_path)
    for path in idn.telemetry_dir(tmp_path).rglob("*.jsonl"):
        path.unlink()
    args = ["advance", "--out", str(tmp_path), "--stage", "published"]
    if branch == "draft":
        args += ["--report-draft", str(tmp_path / "REPORT.md.draft")]
    elif branch == "staging":
        staging = tmp_path / "staging"
        staging.mkdir()
        for name in mf.PUBLISH_FILES:
            (staging / name).write_text("status: success\n")
        args += ["--publish-from", str(staging)]
    else:
        (tmp_path / "REPORT.md").write_text("legacy\n")
    res = manifest_run(*args)
    assert res.exit_code == 1 and "model records are missing" in res.output
    state = json.loads((tmp_path / "panel/manifest.json").read_text())["state"]
    assert state == "validated"
    if branch != "hashes":
        assert not (tmp_path / "REPORT.md").exists()


def test_a_publish_with_every_record_succeeds(tmp_path):
    validated_panel_run(tmp_path)
    res = manifest_run(
        "advance", "--out", str(tmp_path), "--stage", "published",
        "--report-draft", str(tmp_path / "REPORT.md.draft"),
    )  # fmt: skip
    assert res.exit_code == 0, res.output
    assert (tmp_path / "REPORT.md").is_file()


def test_rows_of_an_earlier_invocation_are_not_read(tmp_path, proxy_log):  # noqa: F811
    dispatched(tmp_path)
    assert record(tmp_path, "t5a-1", "old1").exit_code == 0
    assert record(tmp_path, "t5b-1", "old2", "failed").exit_code == 0
    dispatched(tmp_path, tree="tree-2")
    answered(proxy_log, "new1", "gpt-6.1-sol")
    assert record(tmp_path, "t5b-1", "new1").exit_code == 0
    res, out = check(tmp_path, "--agent-id", "new1", "--failed", "t5a-1")
    assert [r["agent_id"] for r in out["records"]] == ["new1"]
    assert (out["distinct_requested"], out["distinct_served"]) == (1, 1)
    assert "no record for failed reviewer t5a-1" in [g["what"] for g in out["gaps"]]


def test_an_earlier_loop_round_does_not_cover_a_failed_reviewer(tmp_path, proxy_log):  # noqa: F811
    answered(proxy_log, "ag2", "claude-sonnet-5-6")
    assert older(tmp_path, "r1", "ag1", "sonnet", "document-loop", 1).exit_code == 0
    assert older(tmp_path, "r2", "ag9", "haiku", "document-loop", 1).exit_code == 0
    assert older(tmp_path, "r1", "ag2", "sonnet", "document-loop", 2).exit_code == 0
    res, out = check(tmp_path, "--agent-id", "ag2", "--failed", "r2")
    assert res.exit_code == 1
    assert [g["what"] for g in out["gaps"]] == ["no record for failed reviewer r2"]
    assert [r["agent_id"] for r in out["records"]] == ["ag2"]
    assert (out["distinct_requested"], out["distinct_served"]) == (1, 1)


# the class floor (issue 1086)

REPORTED = "status: partial\ndegraded_components: [t2_floor_unmet]\n"


def one_class_run(out, log):
    """A panel manifest in state `validated`, every reviewer answered by one GPT model."""
    dispatched(out)
    for n, rid in enumerate(SEATS):
        answered(log, f"ag{n}", "gpt-6.1-sol")
        assert record(out, rid, f"ag{n}").exit_code == 0
    for stage in mf.STATES[mf.STATES.index("collected") : -1]:
        res = manifest_run("advance", "--out", str(out), "--stage", stage)
        assert res.exit_code == 0, res.output
    for name in ("REPORT.md.draft", "return-contract.yaml", "audit.log"):
        (out / name).write_text("status: success\n")


def publish(out):
    return manifest_run(
        "advance", "--out", str(out), "--stage", "published",
        "--report-draft", str(out / "REPORT.md.draft"),
    )  # fmt: skip


@pytest.mark.parametrize(
    "unreported",
    [
        "status: success\n",
        "status: partial\n",
        "status: success\ndegraded_components: [t2_floor_unmet]\n",
    ],
)
def test_a_publish_that_hides_an_unmet_floor_is_refused(
    tmp_path,
    proxy_log,  # noqa: F811
    unreported,
):
    one_class_run(tmp_path, proxy_log)
    (tmp_path / "return-contract.yaml").write_text(unreported)
    res = publish(tmp_path)
    assert res.exit_code == 1 and "the class floor is unmet" in res.output
    assert not (tmp_path / "REPORT.md").exists()
    (tmp_path / "return-contract.yaml").write_text(REPORTED)
    res = publish(tmp_path)
    assert res.exit_code == 0, res.output


def test_an_author_class_added_on_a_reused_manifest_is_applied(tmp_path, proxy_log):  # noqa: F811
    dispatched(tmp_path)
    for n, (rid, (model, _)) in enumerate(SEATS.items()):
        answered(proxy_log, f"ag{n}", model)
        assert record(tmp_path, rid, f"ag{n}").exit_code == 0
    assert close(tmp_path).exit_code == 0
    _, before = check(tmp_path)
    assert before["floor_unmet"] is False
    assert before["classes"] == ["gpt", "muse", "sonnet"]
    again = init(tmp_path, author="gpt")
    assert again["result"] == "reused"
    saved = json.loads((tmp_path / "panel/manifest.json").read_text())
    assert saved["author_class"] == "gpt"
    contract = tmp_path / "return-contract.yaml"
    contract.write_text("status: success\n")
    res, after = check(tmp_path, "--contract", str(contract))
    assert after["floor_unmet"] is True and res.exit_code == 1
    assert "add t2_floor_unmet" in after["gaps"][0]["repair"]


def test_a_gpt_author_leaves_wonsol_two_muse_reviewers():
    res = CliRunner().invoke(
        main,
        ["review", "panel", "resolve", "--template", "@wonsol", "--run-id", "g1",
         "--env", "gateway", "--hard-exclude-class", "gpt", "--strict-distinct"],
    )  # fmt: skip
    assert res.exit_code == 0, res.output
    models = [r["model"] for r in json.loads(res.stdout)["reviewers"]]
    records = [
        {"requested_model": m, "served_model": None, "proof": "none"} for m in models
    ]
    assert len(models) == 2
    assert idn.class_result(records, pnl.load_tiers(), "gpt") == {
        "classes": ["muse"],
        "floor_unmet": True,
    }


def test_a_loop_review_run_again_in_the_same_round_is_recorded_with_reask(tmp_path):
    args = ("r1", "ag1", "sonnet", "document-loop", 1)
    assert older(tmp_path, *args).exit_code == 0
    again = ("r1", "ag2", "sonnet", "document-loop", 1)
    refused = older(tmp_path, *again)
    assert refused.exit_code == 1 and "another agent id" in refused.output
    assert older(tmp_path, *again, "--reask").exit_code == 0
    res, _ = check(tmp_path, "--agent-id", "ag2")
    assert res.exit_code == 0, res.output


@pytest.mark.parametrize("same", [True, False])
def test_a_resolution_is_only_judged_by_the_model_list_it_was_made_with(
    tmp_path,
    proxy_log,  # noqa: F811
    same,
):
    """`resolve --tiers` may use another list than the one the later commands load."""
    dispatched(tmp_path)
    path = tmp_path / "panel" / "resolution.json"
    saved = json.loads(path.read_text())
    saved["tiers_sha256"] = pnl.sha256_json(pnl.load_tiers()) if same else "0" * 64
    path.write_text(json.dumps(saved))
    answered(proxy_log, "ag1", "gpt-6.1-sol")
    advanced = record(tmp_path, next(iter(SEATS)), "ag1")
    checked = identity(
        "check", "--out", str(tmp_path), "--run-id", "run:1", "--agent-id", "ag1"
    )
    if same:
        assert advanced.exit_code == 0, advanced.output
        assert "SUPERCLAUDE_REVIEW_TIERS" not in checked.output
    else:
        assert advanced.exit_code != 0
        assert "SUPERCLAUDE_REVIEW_TIERS" in advanced.output
        assert checked.exit_code != 0
        assert "SUPERCLAUDE_REVIEW_TIERS" in checked.output


@pytest.fixture
def broken_model_list(tmp_path, monkeypatch):
    """A model list that cannot be loaded, as a repository under review may hold."""
    path = tmp_path / "review-tiers.json"
    path.write_text("{")
    monkeypatch.setenv("SUPERCLAUDE_REVIEW_TIERS", str(path))


def test_a_broken_model_list_gives_way_to_the_packaged_one(
    tmp_path,
    proxy_log,  # noqa: F811
    broken_model_list,
):
    for rid, agent, short in (("r1", "ag1", "sonnet"), ("r2", "ag2", "haiku")):
        answered(proxy_log, agent, f"claude-{short}-5-6")
        res = older(tmp_path, rid, agent, short)
        assert res.exit_code == 0, res.output
        assert "using the packaged one" in res.stderr
    res = identity("check", "--out", str(tmp_path), "--run-id", "run:1")
    assert res.exit_code == 0, res.output
    assert "using the packaged one" in res.stderr
    assert json.loads(res.stdout)["classes"] == ["haiku", "sonnet"]


def test_a_broken_model_list_still_fails_a_choice_that_names_its_list(
    tmp_path, broken_model_list
):
    (tmp_path / "panel").mkdir()
    resolution = tmp_path / "panel" / "resolution.json"
    resolution.write_text(
        json.dumps(
            {
                "tiers_sha256": "0" * 64,
                "reviewers": [{"reviewer_id": "t5b-1", "model": "gpt-6.1-sol"}],
            }
        )
    )
    recorded = older(
        tmp_path, "t5b-1", None, None, "document-loop", 1,
        "--resolution", str(resolution),
    )  # fmt: skip
    checked = identity("check", "--out", str(tmp_path), "--run-id", "run:1")
    for res in (recorded, checked):
        assert res.exit_code == 1 and "JSONDecodeError" in res.output, res.output
    assert rows(tmp_path) == []
