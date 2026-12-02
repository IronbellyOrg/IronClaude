"""Plan Task 12: the read-only ``claim-status`` verb (design 14.8)."""

from __future__ import annotations

import json
import re
from datetime import timedelta
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.issue_pipeline import claim_status
from superclaude.cli.issue_pipeline import cli as cli_mod
from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
from superclaude.cli.issue_watch import record
from superclaude.cli.issue_watch.predicates import APPROVAL_FIELD_LABEL
from tests.issue_watch.conftest import (
    APPROVER_ID,
    CYCLE_NOW,
    FIXED_NOW,
    OWN_LOGIN,
    PROJECT_ID,
    T_APPROVED,
    FakeClock,
    GhWorld,
    default_events,
    label_event,
    make_config,
)

N = 9
CANARY = "CANARY-claim-status-NO-LEAK"
LATER = T_APPROVED + timedelta(minutes=1)
CLOSED_APPROVAL = {
    "accepted",
    "not_approved",
    "events_incomplete",
    "approval_before_trigger",
    "approval_before_init",
}


@pytest.fixture
def home(tmp_path, monkeypatch) -> Path:
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "xdg"))
    record.init_state(tmp_path / "state", FIXED_NOW)
    return tmp_path


def make_world(tmp_path: Path, **config_over: object) -> GhWorld:
    return GhWorld(FakeClock(CYCLE_NOW), make_config(tmp_path, **config_over))


def run_verb(world: GhWorld, monkeypatch, tmp_path: Path, *args: str):
    """Run ``claim-status`` over the world's runner with the cycle's own config values."""
    cfg = world.config
    inputs = claim_status.ClaimInputs(
        trigger_label=cfg.trigger_label,
        approval_label=cfg.approval_label,
        approvers=frozenset({APPROVER_ID}),
        excluded_ids=cfg.approval_excluded_ids,
        project_id=cfg.project_id,
        store_created_at=record.FileStore(cfg.state_dir).load().created_at,
    )
    monkeypatch.setattr(cli_mod, "_make_runner", lambda: world.runner)
    monkeypatch.setattr(cli_mod, "_load_claim_inputs", lambda path: (inputs, cfg.repo))
    result = CliRunner().invoke(
        issue_pipeline_group,
        ["claim-status", str(N), "--repo", cfg.repo, "--config", "unused.json", *args],
    )
    assert not world.runner.unexpected, world.runner.unexpected
    for seconds in world.runner.timeouts:
        assert 5.0 <= seconds <= 20.0
    return result


def fields(output: str) -> dict[str, str]:
    return dict(line.split(": ", 1) for line in output.splitlines())


def check(world, monkeypatch, tmp_path, *, code: int) -> dict[str, str]:
    result = run_verb(world, monkeypatch, tmp_path)
    assert result.exit_code == code, result.output
    return fields(result.output)


# --- accepted ---------------------------------------------------------------------


def test_approved_without_a_plan_reply_is_accepted(home, monkeypatch) -> None:
    world = make_world(home).issue(N)
    out = check(world, monkeypatch, home, code=0)
    assert out == {
        "issue": str(N),
        "approval": "accepted",
        "assignee": "own",
        "labels": "ok",
        "edited_since_approval": "no",
        "state": "open",
        "status": "Research",
    }


def test_a_closed_issue_is_refused_although_every_other_gate_holds(
    home, monkeypatch
) -> None:
    """Issue 943: ``cycle._revalidate`` refuses a non-open issue, so must the verb."""
    world = make_world(home).issue(N, reread={"state": "closed"})
    out = check(world, monkeypatch, home, code=1)
    assert out["state"] == "closed"
    assert (out["approval"], out["assignee"], out["labels"]) == (
        "accepted",
        "own",
        "ok",
    )
    assert out["edited_since_approval"] == "no"


def test_approved_through_the_project_field_is_accepted(home, monkeypatch) -> None:
    world = make_world(home, approval_label=APPROVAL_FIELD_LABEL)
    world.issue(N, labels=[world.config.trigger_label])  # the field is no REST label
    out = check(world, monkeypatch, home, code=0)
    assert out["approval"] == "accepted" and out["labels"] == "ok"


def test_an_approved_issue_at_in_review_is_accepted_with_its_status(
    home, monkeypatch
) -> None:
    world = make_world(home).issue(N, items=[{"status": "In review"}])
    out = check(world, monkeypatch, home, code=0)
    assert out["approval"] == "accepted" and out["status"] == "In review"


@pytest.mark.parametrize(
    ("items", "word"),
    [
        ([{"status": CANARY}], "other"),
        ([{"status": None}], "none"),
        ([], "none"),
        ([{"archived": True}], "none"),
        ([{"project_id": "PVT_elsewhere"}], "none"),
        ([{"status": "Implement"}], "Implement"),
        # issue 1057: a Ready claim is at Ready, then at In progress once its worker began
        ([{"status": "Ready"}], "Ready"),
        ([{"status": "In progress"}], "In progress"),
    ],
)
def test_no_status_is_refused_and_unknown_text_is_not_echoed(
    home, monkeypatch, items, word
) -> None:
    world = make_world(home).issue(N, items=items)
    result = run_verb(world, monkeypatch, home)
    assert result.exit_code == 0, result.output
    assert fields(result.output)["status"] == word
    assert CANARY not in result.output


# --- refusals: each prints its closed word and exits non-zero ------------------------


def test_a_revoked_approval(home, monkeypatch) -> None:
    world = make_world(home)
    off = label_event(
        3, "unlabeled", world.config.approval_label, LATER, actor_id=APPROVER_ID
    )
    world.issue(N, events=[*default_events(world.config), off])
    out = check(world, monkeypatch, home, code=1)
    assert out["approval"] == "not_approved"
    assert out["edited_since_approval"] == "n/a"


def test_a_reassigned_issue(home, monkeypatch) -> None:
    world = make_world(home).issue(N, assignees=["someone-else"])
    out = check(world, monkeypatch, home, code=1)
    assert out["assignee"] == "other" and out["approval"] == "accepted"


def test_a_removed_trigger_label(home, monkeypatch) -> None:
    world = make_world(home)
    world.issue(N, labels=[world.config.approval_label])
    out = check(world, monkeypatch, home, code=1)
    assert out["labels"] == "missing_trigger" and out["approval"] == "accepted"


def test_a_removed_approval_label(home, monkeypatch) -> None:
    world = make_world(home, approval_label="plan-approved")
    world.issue(N, labels=[world.config.trigger_label])
    out = check(world, monkeypatch, home, code=1)
    assert out["labels"] == "missing_approval" and out["approval"] == "not_approved"


def test_an_edit_after_the_approval(home, monkeypatch) -> None:
    world = make_world(home).issue(
        N,
        edits={
            "comments": [
                {"id": 77, "author": "a-person", "created_at": LATER, "edited_at": None}
            ]
        },
    )
    out = check(world, monkeypatch, home, code=1)
    assert out["edited_since_approval"] == "yes" and out["approval"] == "accepted"


def test_an_own_login_comment_after_the_approval_is_no_edit(home, monkeypatch) -> None:
    world = make_world(home).issue(
        N,
        edits={
            "comments": [
                {"id": 77, "author": OWN_LOGIN, "created_at": LATER, "edited_at": None}
            ]
        },
    )
    out = check(world, monkeypatch, home, code=0)
    assert out["edited_since_approval"] == "no"


def test_an_unapproved_issue_prints_the_reason(home, monkeypatch) -> None:
    world = make_world(home).issue(N, events=default_events(make_config(home))[:1])
    out = check(world, monkeypatch, home, code=1)
    assert out["approval"] in CLOSED_APPROVAL - {"accepted"}


def test_a_failed_read_prints_a_closed_refusal_and_nothing_else(
    home, monkeypatch
) -> None:
    world = make_world(home).issue(N)
    world.fail("events", "failed", n=N)
    result = run_verb(world, monkeypatch, home)
    assert result.exit_code == 1
    assert re.fullmatch(r"refused:[a-z_]+\n", result.output), result.output


# --- the real loader --------------------------------------------------------------------


def test_the_loader_reads_the_store_and_the_config_and_writes_nothing(
    home, monkeypatch
) -> None:
    cfg = make_config(home)
    path = home / "issue-watch.json"
    path.write_text(
        json.dumps(
            {
                "schema_version": 1,
                "project_id": PROJECT_ID,
                "worktree": str(cfg.worktree),
                "approvers_file": str(cfg.approvers_file),
                "state_dir": str(cfg.state_dir),
                "approval_excluded_ids": [5],
            }
        )
    )
    before = sorted(p.name for p in home.rglob("*"))
    inputs, repo = cli_mod._load_claim_inputs(path)
    assert sorted(p.name for p in home.rglob("*")) == before
    assert inputs.approvers == frozenset({APPROVER_ID})
    assert inputs.excluded_ids == frozenset({5})
    assert inputs.store_created_at == FIXED_NOW and inputs.project_id == PROJECT_ID
    assert repo == cfg.repo


def test_a_missing_store_is_a_closed_refusal_before_any_call(
    tmp_path, monkeypatch
) -> None:
    cfg = make_config(tmp_path)  # no store was initialised
    path = tmp_path / "issue-watch.json"
    path.write_text(
        json.dumps(
            {
                "schema_version": 1,
                "project_id": PROJECT_ID,
                "worktree": str(cfg.worktree),
                "approvers_file": str(cfg.approvers_file),
                "state_dir": str(cfg.state_dir),
            }
        )
    )
    world = GhWorld(FakeClock(CYCLE_NOW), cfg)
    monkeypatch.setattr(cli_mod, "_make_runner", lambda: world.runner)
    result = CliRunner().invoke(
        issue_pipeline_group, ["claim-status", str(N), "--config", str(path)]
    )
    assert result.exit_code == 1 and result.output == "refused:store_missing\n"
    assert world.runner.calls == []


def test_a_repo_that_differs_from_the_configs_is_refused_before_any_call(
    home, monkeypatch
) -> None:
    world = make_world(home).issue(N)
    result = run_verb(world, monkeypatch, home)
    cfg = world.config
    inputs = claim_status.ClaimInputs(
        "t", "a", frozenset(), frozenset(), "P", FIXED_NOW
    )
    monkeypatch.setattr(cli_mod, "_load_claim_inputs", lambda path: (inputs, cfg.repo))
    calls = len(world.runner.calls)
    again = CliRunner().invoke(
        issue_pipeline_group,
        ["claim-status", str(N), "--repo", "Other/Repo", "--config", "x.json"],
    )
    assert result.exit_code == 0
    assert again.exit_code == 1 and again.output == "refused:repo-mismatch\n"
    assert len(world.runner.calls) == calls


def test_a_bad_repo_is_refused_before_any_call(monkeypatch) -> None:
    result = CliRunner().invoke(
        issue_pipeline_group, ["claim-status", str(N), "--repo", "a/b/c"]
    )
    assert result.exit_code == 1 and result.output == "refused:bad-repo\n"


def test_claim_status_help_exits_zero() -> None:
    result = CliRunner().invoke(issue_pipeline_group, ["claim-status", "--help"])
    assert result.exit_code == 0
    assert "--repo" in result.output and "--config" in result.output


# --- read-only proof ---------------------------------------------------------------------


def test_the_verb_only_reads_and_writes_nothing(home, monkeypatch) -> None:
    world = make_world(home).issue(N)
    before = sorted(p.name for p in home.rglob("*"))
    result = run_verb(world, monkeypatch, home)
    assert result.exit_code == 0, result.output
    assert sorted(p.name for p in home.rglob("*")) == before
    argvs = world.gh_argvs
    assert argvs and all(a[0] == "gh" for a in argvs)
    for argv in map(list, argvs):
        text = " ".join(argv)
        assert not re.search(
            r"mutation|--method (POST|PUT|PATCH|DELETE)|-X |orca", text
        )
        if argv[:3] == ["gh", "api", "graphql"]:
            assert next(a for a in argv if a.startswith("query=")).startswith(
                "query=query("
            )
        elif argv[:3] != ["gh", "api", "user"]:
            assert argv[2:4] == ["--method", "GET"], argv
    assert not [c for c in world.runner.calls if c[0][0] != "gh"]


def test_the_module_names_no_write_form() -> None:
    source = Path(claim_status.__file__).read_text("utf-8")
    assert not re.search(
        r'"POST"|"PUT"|"PATCH"|"DELETE"|\bmutation\b|\bopen\(|write_|\.mkdir|subprocess',
        source,
    )
