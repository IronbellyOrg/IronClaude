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
from superclaude.cli.issue_watch import cycle, record
from superclaude.cli.issue_watch import github as gh
from superclaude.cli.issue_watch.predicates import APPROVAL_FIELD_LABEL, ApproverPolicy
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
    result,
    role_reply,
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


def policy_for(
    cfg,
    *,
    static: frozenset[int] | None = None,
    excluded: frozenset[int] | None = None,
    launch: frozenset[int] = frozenset(),
    rule: str = "off",
) -> ApproverPolicy:
    return ApproverPolicy(
        cfg.repo,
        frozenset({APPROVER_ID}) if static is None else static,
        cfg.approval_excluded_ids if excluded is None else excluded,
        launch,
        role_rule=rule,
    )


def script_roles(world: GhWorld, maintain=(), admin=()) -> None:
    """Script the two role lists (one page each) on the world's runner."""
    for permission, rows in (("maintain", maintain), ("admin", admin)):
        argv = tuple(gh.argv_role_holders(world.config.repo, permission, 1))
        world.runner.script[argv] = role_reply(
            list(rows), ["content-type: application/json"], argv=argv
        )


def holder(uid: int) -> dict:
    return {
        "id": uid,
        "type": "User",
        "role_name": "maintain",
        "permissions": {"admin": False, "maintain": True},
    }


def run_verb(
    world: GhWorld,
    monkeypatch,
    tmp_path: Path,
    *args: str,
    policy: ApproverPolicy | None = None,
):
    """Run ``claim-status`` over the world's runner with the cycle's own config values."""
    cfg = world.config
    inputs = claim_status.ClaimInputs(
        trigger_label=cfg.trigger_label,
        approval_label=cfg.approval_label,
        policy=policy or policy_for(cfg),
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


def check(world, monkeypatch, tmp_path, *, code: int, policy=None) -> dict[str, str]:
    result = run_verb(world, monkeypatch, tmp_path, policy=policy)
    assert result.exit_code == code, result.output
    return fields(result.output)


FIRST_SEVEN = [
    "issue",
    "approval",
    "assignee",
    "labels",
    "edited_since_approval",
    "state",
    "status",
]


# --- accepted ---------------------------------------------------------------------


def test_approved_without_a_plan_reply_is_accepted(home, monkeypatch) -> None:
    world = make_world(home).issue(N)
    result = run_verb(world, monkeypatch, home)
    assert result.exit_code == 0, result.output
    out = fields(result.output)
    assert [line.split(": ")[0] for line in result.output.splitlines()][:7] == (
        FIRST_SEVEN
    )
    assert {k: out[k] for k in FIRST_SEVEN} == {
        "issue": str(N),
        "approval": "accepted",
        "assignee": "own",
        "labels": "ok",
        "edited_since_approval": "no",
        "state": "open",
        "status": "Research",
    }
    assert out["approver_source"] == "static"
    assert out["approver_role_state"] == "off"
    assert out["launch_account"] == "unknown"
    assert out["approver_evidence"] == "verb_snapshot"
    assert "role_read_kind" not in out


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
    assert inputs.policy.static_ids == frozenset({APPROVER_ID})
    assert inputs.policy.excluded_ids == frozenset({5})
    assert inputs.policy.role_rule == "off" and inputs.policy.launch_ids == frozenset()
    assert not hasattr(inputs, "approvers") and not hasattr(inputs, "excluded_ids")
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
        "t",
        "a",
        ApproverPolicy("", frozenset(), frozenset(), frozenset()),
        "P",
        FIXED_NOW,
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


# --- source mode: the list is read from the trusted branch (issue 900, Task 8) -------


SOURCE = cycle.ApproversSource(
    gh.REPO, "integration", ".github/issue-watch-approvers/IronClaude.txt"
)


def run_source_verb(world: GhWorld, monkeypatch, home: Path):
    """The real loader over a source-mode config file; the list comes from the world."""
    cfg = world.config
    path = home / "source.json"
    path.write_text(
        json.dumps(
            {
                "schema_version": 1,
                "project_id": cfg.project_id,
                "worktree": str(cfg.worktree),
                "approvers_source": {
                    "repo": SOURCE.repo,
                    "branch": SOURCE.branch,
                    "path": SOURCE.path,
                },
                "state_dir": str(cfg.state_dir),
            }
        )
    )
    monkeypatch.setattr(cli_mod, "_make_runner", lambda: world.runner)
    before = sorted(p.name for p in home.rglob("*"))
    result = CliRunner().invoke(
        issue_pipeline_group, ["claim-status", str(N), "--config", str(path)]
    )
    assert not world.runner.unexpected, world.runner.unexpected
    assert sorted(p.name for p in home.rglob("*")) == before  # nothing was written
    assert not (cfg.state_dir / cycle.APPROVERS_CACHE_FILE).exists()
    return result


def test_source_mode_accepts_an_approval_from_a_listed_account(
    home, monkeypatch
) -> None:
    world = make_world(home, approvers_file=None, approvers_source=SOURCE).issue(N)
    world.account_id = APPROVER_ID + 1  # the host is not the listed approver
    result = run_source_verb(world, monkeypatch, home)
    assert result.exit_code == 0, result.output
    assert fields(result.output)["approval"] == "accepted"
    lists = [a for a in world.gh_argvs if any("object(expression" in x for x in a)]
    assert len(lists) == 1  # one list read


def test_source_mode_refuses_a_listed_host_account_when_the_config_omits_the_owner(
    home, monkeypatch
) -> None:
    """The config has no owner_account_id, so only `gh api user` names the host (issue 900)."""
    world = make_world(home, approvers_file=None, approvers_source=SOURCE).issue(N)
    world.account_id = APPROVER_ID  # the host is signed in as the listed approver
    result = run_source_verb(world, monkeypatch, home)
    assert result.exit_code == 1, result.output
    assert fields(result.output)["approval"] == "not_approved"


def test_source_mode_refuses_an_approval_from_an_unlisted_account(
    home, monkeypatch
) -> None:
    world = make_world(home, approvers_file=None, approvers_source=SOURCE).issue(N)
    world.approvers_text = f"# somebody else\n{APPROVER_ID + 1}\n"
    result = run_source_verb(world, monkeypatch, home)
    assert result.exit_code == 1, result.output
    assert fields(result.output)["approval"] == "not_approved"


def test_source_mode_with_an_unreadable_list_is_a_closed_refusal(
    home, monkeypatch
) -> None:
    world = make_world(home, approvers_file=None, approvers_source=SOURCE).issue(N)
    world.fail("approvers", "failed", times=None)
    result = run_source_verb(world, monkeypatch, home)
    assert result.exit_code == 2 and result.output == "refused:approvers_unreadable\n"


@pytest.mark.parametrize(
    ("maintain", "admin", "account", "allowed", "code"),
    [
        ((APPROVER_ID,), (), APPROVER_ID + 1, True, 0),  # a maintain holder
        ((), (), APPROVER_ID, True, 1),  # the launch account with write only
        ((), (APPROVER_ID,), APPROVER_ID, True, 0),
        ((), (APPROVER_ID,), APPROVER_ID, False, 1),
    ],
)
def test_roles_only_config_through_the_real_loader(
    home, monkeypatch, maintain, admin, account, allowed, code
) -> None:
    """No list and no owner_account_id: the role lists are the only approvers."""
    world = make_world(home, approvers_file=None, approver_roles=True).issue(N)
    world.account_id = account
    script_roles(
        world,
        maintain=[holder(i) for i in maintain],
        admin=[
            {**holder(i), "role_name": "admin", "permissions": {"admin": True}}
            for i in admin
        ],
    )
    cfg = world.config
    path = home / "roles.json"
    path.write_text(
        json.dumps(
            {
                "schema_version": 1,
                "project_id": cfg.project_id,
                "worktree": str(cfg.worktree),
                "approver_roles": "on",
                "approval_launch_account_allowed": allowed,
                "state_dir": str(cfg.state_dir),
            }
        )
    )
    monkeypatch.setattr(cli_mod, "_make_runner", lambda: world.runner)
    result = CliRunner().invoke(
        issue_pipeline_group, ["claim-status", str(N), "--config", str(path)]
    )
    assert not world.runner.unexpected, world.runner.unexpected
    assert result.exit_code == code, result.output


def test_a_bad_repo_is_refused_before_any_call(monkeypatch) -> None:
    result = CliRunner().invoke(
        issue_pipeline_group, ["claim-status", str(N), "--repo", "a/b/c"]
    )
    assert result.exit_code == 1 and result.output == "refused:bad-repo\n"


def test_claim_status_help_exits_zero() -> None:
    result = CliRunner().invoke(issue_pipeline_group, ["claim-status", "--help"])
    assert result.exit_code == 0
    assert "--repo" in result.output and "--config" in result.output


# --- approver roles (issue 753, Task 8) ---------------------------------------------------

ROLE_FAIL_403 = result(
    stderr="gh: Must have push access to view repository collaborators. (HTTP 403)\n",
    returncode=1,
)


def role_only_world(home, rule: str, **roles):
    """The approval is by APPROVER_ID, who is on no list but holds maintain."""
    world = make_world(home).issue(N)
    script_roles(world, maintain=[holder(APPROVER_ID)])
    for permission, reply in roles.items():
        argv = tuple(gh.argv_role_holders(world.config.repo, permission, 1))
        world.runner.script[argv] = reply
    policy = policy_for(world.config, static=frozenset({1}), rule=rule)
    return world, policy


def test_a_role_only_maintainer_follows_the_rule_and_the_roster(
    home, monkeypatch
) -> None:
    world, policy = role_only_world(home, "on")
    on = check(world, monkeypatch, home, code=0, policy=policy)
    assert on["approval"] == "accepted" and on["approver_source"] == "role"
    world, policy = role_only_world(home, "off")
    off = check(world, monkeypatch, home, code=1, policy=policy)
    assert off["approval"] != "accepted" and off["approver_role_state"] == "off"
    world, policy = role_only_world(home, "on", maintain=ROLE_FAIL_403)
    bad = check(world, monkeypatch, home, code=1, policy=policy)
    assert bad["approval"] != "accepted"
    assert bad["approver_detail"] == "roles_unreadable"


def test_a_readable_roster_is_reported_with_its_read_time(home, monkeypatch) -> None:
    world, policy = role_only_world(home, "on")
    out = check(world, monkeypatch, home, code=0, policy=policy)
    assert out["approver_role_state"] == "ok"
    assert out["approver_evidence"] == "verb_snapshot"
    assert re.fullmatch(
        r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", out["approver_evidence_read_at"]
    )
    assert "role_read_kind" not in out


def test_a_plain_403_on_the_list_is_unreadable_and_the_exit_code_is_unchanged(
    home, monkeypatch
) -> None:
    # a static approver stays accepted (exit 0) although the roster cannot be read
    world, _ = role_only_world(home, "on", maintain=ROLE_FAIL_403)
    policy = policy_for(world.config, rule="on")
    out = check(world, monkeypatch, home, code=0, policy=policy)
    assert out["approver_role_state"] == "unreadable"
    assert out["role_read_kind"] == "cannot_list"
    assert out["approver_evidence_read_at"] == "none"
    assert out["approver_evidence"] == "verb_snapshot"


def test_an_excluded_id_is_refused_whatever_its_role(home, monkeypatch) -> None:
    world, _ = role_only_world(home, "on")
    policy = policy_for(
        world.config,
        static=frozenset({APPROVER_ID}),
        excluded=frozenset({APPROVER_ID}),
        rule="on",
    )
    out = check(world, monkeypatch, home, code=1, policy=policy)
    assert out["approval"] != "accepted"
    assert out["approver_detail"] == "excluded"


def test_the_launch_account_line_is_known_only_with_an_owner_account(
    home, monkeypatch
) -> None:
    world = make_world(home).issue(N)
    policy = policy_for(world.config, launch=frozenset({77}))
    assert (
        check(world, monkeypatch, home, code=0, policy=policy)["launch_account"]
        == "known"
    )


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


def test_the_signed_in_account_makes_the_launch_account_known(
    home, monkeypatch
) -> None:
    """C-0536: the line reads the policy the approval was judged with."""
    world = make_world(home, approvers_file=None, approvers_source=SOURCE).issue(N)
    result = run_source_verb(world, monkeypatch, home)
    assert fields(result.output)["launch_account"] == "known"
