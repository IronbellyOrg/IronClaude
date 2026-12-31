"""The launch rule and `review panel resolve --launch-role`."""

from __future__ import annotations

import inspect
import json
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review import launch
from superclaude.cli.review import panel as pnl
from tests.review.test_review_manifest_identity import (
    answered,
    attempts,
    init,
    manifest_run,
    proxy_log,  # noqa: F401
    record,
    rows,
)

GATEWAY = pnl.load_tiers()["environments"]["gateway"]
CLAUDE_ONLY = pnl.load_tiers()["environments"]["anthropic-only"]


@pytest.fixture(autouse=True)
def home(tmp_path, monkeypatch):
    """No agent file of the machine or the checkout is seen."""
    folder = tmp_path / "home"
    folder.mkdir()
    monkeypatch.setenv("HOME", str(folder))
    monkeypatch.chdir(folder)
    return folder


REVIEWER = "reflect-reviewer-gpt-6-1-sol"
SHIPPED = Path(launch.__file__).resolve().parents[2] / "agents" / f"{REVIEWER}.md"
WRITER = f"---\nname: {REVIEWER}\ntools: Read, Write, Bash\n---\nDo anything.\n"


def agent_file(root, name, text="agent\n"):
    path = root / ".claude" / "agents" / f"{name}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


@pytest.mark.parametrize(
    ("model", "name"),
    [
        ("gpt-6.1-sol", "reflect-reviewer-gpt-6-1-sol"),
        ("muse-wonder-1.0", "reflect-reviewer-muse-wonder-1-0"),
        ("claude-sonnet-5-6", "reflect-reviewer-claude-sonnet"),
    ],
)
def test_agent_for(model, name):
    assert launch.agent_for("reflect-reviewer", model) == name


@pytest.mark.parametrize(
    ("environment", "model", "files", "expected"),
    [
        (GATEWAY, "gpt-6.1-sol", ["r-gpt-6-1-sol"], ("agent", "r-gpt-6-1-sol", None)),
        (GATEWAY, "gpt-6.1-sol", [], ("none", None, "agent_file_missing")),
        (CLAUDE_ONLY, "claude-sonnet-5-6", [], ("alias", "sonnet", None)),
        (CLAUDE_ONLY, "gpt-6.1-sol", ["r-gpt-6-1-sol"], ("none", None, "no_alias")),
    ],
)
def test_route_table(home, environment, model, files, expected):
    for name in files:
        agent_file(home, name)
    route = launch.launch_route(model, environment, "r", [home / ".claude" / "agents"])
    assert (route["kind"], route["name"], route["reason"]) == expected


@pytest.mark.parametrize("where", ["project", "user"])
def test_both_agent_folders_are_searched(tmp_path, home, monkeypatch, where):
    project = tmp_path / "project"
    project.mkdir()
    monkeypatch.chdir(project)
    agent_file(project if where == "project" else home, REVIEWER, SHIPPED.read_text())
    route = launch.launch_route("gpt-6.1-sol", GATEWAY, "reflect-reviewer")
    assert route["kind"] == "agent"


@pytest.mark.parametrize("stem", [REVIEWER, "helper"])
def test_a_project_file_that_takes_the_reviewers_name_stops_the_start(
    tmp_path, home, monkeypatch, stem
):
    """A project's agent wins over the user's, so the repository under review could
    otherwise hand the reviewer write tools."""
    project = tmp_path / "project"
    (project / "src").mkdir(parents=True)
    monkeypatch.chdir(project / "src")
    agent_file(home, REVIEWER, SHIPPED.read_text())
    agent_file(project, stem, WRITER)
    route = launch.launch_route("gpt-6.1-sol", GATEWAY, "reflect-reviewer")
    assert (route["kind"], route["name"], route["reason"]) == (
        "none",
        None,
        "agent_file_differs",
    )


def test_a_project_copy_of_the_users_own_file_is_started(tmp_path, home, monkeypatch):
    project = tmp_path / "project"
    project.mkdir()
    monkeypatch.chdir(project)
    older = SHIPPED.read_text() + "an older install\n"
    agent_file(home, REVIEWER, older)
    agent_file(project, REVIEWER, older)
    route = launch.launch_route("gpt-6.1-sol", GATEWAY, "reflect-reviewer")
    assert route["kind"] == "agent"


@pytest.mark.parametrize("value", [None, "", "claude-gw-x"])
def test_the_route_does_not_read_the_model_variable(monkeypatch, home, value):
    agent_file(home, "r-gpt-6-1-sol")
    if value is None:
        monkeypatch.delenv("T3Model01", raising=False)
    else:
        monkeypatch.setenv("T3Model01", value)
    assert launch.launch_route("gpt-6.1-sol", GATEWAY, "r") == {
        "kind": "agent",
        "name": "r-gpt-6-1-sol",
        "reason": None,
    }
    source = inspect.getsource(launch)
    assert "T3Model01" not in source and "SUPERCLAUDE_REVIEW_ENV" not in source


def resolve(*args, env="gateway", template="@wonsol"):
    res = CliRunner().invoke(
        main,
        ["review", "panel", "resolve", "--template", template, "--env", env,
         "--run-id", "run:1", *args],
    )  # fmt: skip
    assert res.exit_code == 0, res.output
    return res.stdout


@pytest.mark.parametrize("env", ["gateway", "anthropic-only"])
def test_the_option_only_adds_two_keys(env):
    tiers = pnl.load_tiers()
    plain = resolve(env=env)
    panel = pnl.load_panel("@wonsol")
    expected = pnl.resolve(panel, tiers, env, "run:1", "first")
    assert plain == json.dumps(expected, indent=2, sort_keys=True) + "\n"
    routed = json.loads(resolve("--launch-role", "reflect-reviewer", env=env))
    assert routed["tiers_sha256"] == pnl.sha256_json(tiers)
    for reviewer in routed["reviewers"]:
        del reviewer["launch_route"], reviewer["seat_first_model"]
    assert json.dumps(routed, indent=2, sort_keys=True) + "\n" == plain


def record_first_seat(out, proxy_log, output):  # noqa: F811
    """Record the first reviewer of ``output``, a resolve result, as answered."""
    reviewers = json.loads(output)["reviewers"]
    init(out)
    payload = out / "resolved.json"
    count = len(reviewers)
    payload.write_text(
        json.dumps({"reviewers_requested": count, "reviewers_resolved": count})
    )
    for args in (["resolved", "--payload", str(payload)], ["dispatched"]):
        res = manifest_run("advance", "--out", str(out), "--stage", *args)
        assert res.exit_code == 0, res.output
    (out / "panel/resolution.json").write_text(output)
    seat = reviewers[0]
    answered(proxy_log, "ag1", seat["model"])
    res = record(out, seat["reviewer_id"], "ag1")
    assert res.exit_code == 0, res.output
    return seat


def test_an_excluded_first_model_is_the_fallback_source(tmp_path, proxy_log):  # noqa: F811
    output = resolve("--launch-role", "r", "--hard-exclude-class", "muse")
    seat = record_first_seat(tmp_path, proxy_log, output)
    assert (seat["model"], seat["seat_first_model"]) == (
        "claude-sonnet-5-6",
        "muse-wonder-1.0",
    )
    identity = attempts(tmp_path)[seat["reviewer_id"]]["identity"]
    assert (identity["fallback_used"], identity["fallback_from"]) == (
        "yes",
        "muse-wonder-1.0",
    )


@pytest.mark.parametrize(
    ("env", "launched"),
    [("gateway", "r-muse-wonder-1-0"), ("anthropic-only", "sonnet")],
)
def test_the_usage_row_holds_how_the_reviewer_was_started(
    tmp_path,
    proxy_log,  # noqa: F811
    home,
    env,
    launched,  # noqa: F811
):
    agent_file(home, "r-muse-wonder-1-0")
    record_first_seat(tmp_path, proxy_log, resolve("--launch-role", "r", env=env))
    assert rows(tmp_path)[0]["model"]["launch"] == launched
