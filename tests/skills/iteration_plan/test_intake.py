"""intake (wave 0): the live reads, the stops and the run folder. A fake `gh`."""

import copy
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

SKILL = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-iteration-plan-protocol"
)
sys.path.insert(0, str(SKILL / "scripts"))
import iterplan  # noqa: E402
from lib import gh, state  # noqa: E402

from .conftest import fail  # noqa: E402

SAMPLE = json.loads(
    (Path(__file__).parent / "fixtures" / "team-sample.json").read_text()
)
NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
TOKEN = "ghp_" + "a" * 36


def project(
    iterations=None,
    pipeline=("None", "Worktree", "Full", "Full Submit"),
    with_iteration=True,
):
    its = (
        iterations
        if iterations is not None
        else [
            {
                "id": "it3",
                "title": "Iteration 3",
                "startDate": "2026-11-30",
                "duration": 14,
            },
            {
                "id": "it4",
                "title": "Iteration 4",
                "startDate": "2026-12-14",
                "duration": 14,
            },
        ]
    )
    nodes = [
        {
            "__typename": "ProjectV2SingleSelectField",
            "id": "F-status",
            "name": "Status",
            "options": [
                {"id": f"s-{w}", "name": w}
                for w in ("Backlog", "Research", "Spec", "Plan", "Debug", "Ready")
            ],
        },
        {
            "__typename": "ProjectV2SingleSelectField",
            "id": "F-pipe",
            "name": "Pipeline",
            "options": [{"id": f"p-{w}", "name": w} for w in pipeline],
        },
    ]
    if with_iteration:
        nodes.append(
            {
                "__typename": "ProjectV2IterationField",
                "id": "F-iter",
                "name": "Iteration",
                "configuration": {"iterations": its, "completedIterations": []},
            }
        )
    return json.dumps(
        {
            "data": {
                "organization": {
                    "projectV2": {
                        "id": "PVT_1",
                        "title": "Board",
                        "fields": {"nodes": nodes},
                    }
                }
            }
        }
    )


class World:
    """A scripted GitHub: answers by the exact api path; anything unexpected fails, so a test sees a call it did not plan."""

    def __init__(self):
        self.calls = []
        self.answers = {
            "auth status": gh.Result(0, ""),
            "user": gh.Result(
                0, json.dumps({"login": "kim-sample", "id": 4242, "type": "User"})
            ),
            "repos/sample-org/web": gh.Result(
                0,
                json.dumps(
                    {
                        "node_id": "R_web",
                        "full_name": "sample-org/web",
                        "default_branch": "main",
                        "private": True,
                        "fork": False,
                        "owner": {"login": "sample-org"},
                        "permissions": {"push": True},
                    }
                ),
            ),
            "repos/sample-org/docs": gh.Result(
                0,
                json.dumps(
                    {
                        "node_id": "R_docs",
                        "full_name": "sample-org/docs",
                        "default_branch": "main",
                        "private": True,
                        "fork": False,
                        "owner": {"login": "Sample-Org"},
                        "permissions": {"push": True},
                    }
                ),
            ),
            "graphql": gh.Result(0, project()),
            "orgs/sample-org/issue-fields": gh.Result(
                0,
                json.dumps(
                    [
                        {
                            "id": "IF1",
                            "name": "Approved",
                            "data_type": "single_select",
                            "options": [
                                {"id": "o1", "name": "Yes"},
                                {"id": "o2", "name": "No"},
                            ],
                        }
                    ]
                ),
            ),
            "repos/sample-org/web/collaborators/lou-sample/permission": gh.Result(
                0, json.dumps({"permission": "write"})
            ),
            "repos/sample-org/web/milestones?state=open": gh.Result(0, "[]"),
        }

    def run(self, args):
        self.calls.append(list(args))
        if args[:2] == ["auth", "status"]:
            key = "auth status"
        elif args[0] == "api":
            key = "graphql" if args[1] == "graphql" else args[1]
        else:
            key = " ".join(args)
        return self.answers.get(key) or gh.Result(1, "", f"fake: no answer for {key}")

    def write_calls(self):
        return [
            c
            for c in self.calls
            if any(f in c for f in ("-X", "--method", "--input"))
            or "mutation" in " ".join(c).lower()
        ]


@pytest.fixture
def world(monkeypatch):
    w = World()
    monkeypatch.setattr(gh, "default_transport", lambda: w)
    real = gh.Gh
    monkeypatch.setattr(
        iterplan.ghmod, "Gh", lambda cfg: real(cfg, sleep=lambda s: None)
    )
    monkeypatch.setattr(state, "utc_now", lambda: NOW)
    return w


def team(tmp_path, edit=None):
    raw = copy.deepcopy(SAMPLE)
    raw["run_root"] = str(tmp_path / "runs")
    if edit:
        edit(raw)
    p = tmp_path / "team.json"
    p.write_text(json.dumps(raw))
    return p


def drive(capsys, *argv):
    code = iterplan.main(list(argv))
    out = capsys.readouterr().out
    lines = [ln for ln in out.splitlines() if ln.startswith("ITERPLAN ")]
    assert len(lines) == 1, out
    return code, lines[0], out


def runs(tmp_path):
    root = tmp_path / "runs"
    return sorted(root.iterdir()) if root.exists() else []


def intake(capsys, tmp_path, *extra, edit=None):
    return drive(
        capsys,
        "intake",
        "--config",
        str(team(tmp_path, edit)),
        *extra,
    )


# ---------------------------------------------------------------- a clean intake
def test_a_clean_intake_makes_the_run_with_facts_a_config_copy_and_a_record(
    world, tmp_path, capsys
):
    code, line, out = intake(capsys, tmp_path)
    assert code == 0 and " intake ok " in line
    (run_dir,) = runs(tmp_path)
    run = state.open_run(run_dir)
    assert f" dir={run_dir.resolve()}" in line
    assert (
        run.p("config.lock.json").read_bytes() == (tmp_path / "team.json").read_bytes()
    )
    record = run.p("record.md").read_text()
    assert (
        record.splitlines()[0] == "Status: incomplete"
        and "RF_PLACEHOLDER" not in record
        and "Models: session=" in record
    )
    assert state.ended_waves(run) == [0] and state.next_wave(run) == 1
    facts = json.loads(run.p("facts.json").read_text())
    it = facts["iteration"]  # the ClickUp skill reads these
    assert (it["id"], it["title"], it["start"], it["end"]) == (
        "it4",
        "Iteration 4",
        "2026-12-14",
        "2026-12-28",
    )
    assert facts["ending_iteration"]["title"] == "Iteration 3"
    assert facts["repositories"]["WEB"]["node_id"] == "R_web"
    assert facts["repositories"]["WEB"]["watcher_ready"] is True
    assert facts["project_write"] == "unknown" and facts["writer"]["type"] == "User"
    assert (
        facts["release"]["status"]["option_id"] == "s-Ready"
        and facts["release"]["approved"]["option_id"] == "o1"
    )
    assert "kim-sample" not in out and world.write_calls() == []


def test_the_iteration_is_picked_by_start_date_or_named_and_must_exist(
    world, tmp_path, capsys
):
    code, line, _ = intake(capsys, tmp_path, "--iteration", "Iteration 9")
    assert code == 2 and "E-ITER-NO-ITERATION" in line and not runs(tmp_path)
    code, line, _ = intake(capsys, tmp_path, "--iteration", "Iteration 3")
    assert code == 0
    facts = json.loads(state.open_run(runs(tmp_path)[0]).p("facts.json").read_text())
    assert facts["iteration"]["title"] == "Iteration 3"


# ---------------------------------------------------------------- the stops
def test_a_writer_mismatch_exits_4_and_makes_no_run(world, tmp_path, capsys):
    world.answers["user"] = gh.Result(
        0, json.dumps({"login": "someone-else", "id": 1, "type": "User"})
    )
    code, line, _ = intake(capsys, tmp_path)
    assert code == 4 and "E-ITER-WRITER" in line and not runs(tmp_path)


def test_no_gh_sign_in_exits_4_before_any_other_call(world, tmp_path, capsys):
    world.answers["auth status"] = fail("not logged in")
    code, line, _ = intake(capsys, tmp_path)
    assert code == 4 and "E-ITER-GH-AUTH" in line
    assert all(c[:2] == ["auth", "status"] for c in world.calls)


def test_a_config_that_is_missing_or_invalid_exits_2(world, tmp_path, capsys):
    code, line, _ = drive(capsys, "intake", "--config", str(tmp_path / "absent.json"))
    assert code == 2 and "E-ITER-CONFIG-MISSING" in line
    code, line, _ = intake(
        capsys, tmp_path, edit=lambda raw: raw.update({"surprise": 1})
    )
    assert code == 2 and "E-ITER-CONFIG-INVALID" in line and not runs(tmp_path)


def test_repositories_are_checked_for_owner_fork_parent_and_readability(
    world, tmp_path, capsys
):
    web = json.loads(world.answers["repos/sample-org/web"].out)
    world.answers["repos/sample-org/web"] = gh.Result(
        0, json.dumps({**web, "owner": {"login": "other-org"}})
    )
    code, line, _ = intake(capsys, tmp_path)
    assert code == 4 and "E-ITER-REPO-REFUSED" in line
    world.answers["repos/sample-org/web"] = gh.Result(
        0, json.dumps({**web, "full_name": "sample-org/web-renamed"})
    )
    code, line, _ = intake(capsys, tmp_path)
    assert (
        code == 4 and "E-ITER-REPO-REFUSED" in line and "sample-org/web-renamed" in line
    )
    world.answers["repos/sample-org/web"] = gh.Result(0, json.dumps(web))
    docs = json.loads(world.answers["repos/sample-org/docs"].out)
    world.answers["repos/sample-org/docs"] = gh.Result(
        0, json.dumps({**docs, "fork": True, "parent": {"full_name": "Sample-Org/Web"}})
    )
    code, line, _ = intake(capsys, tmp_path)
    assert code == 4 and "fork parent" in line
    world.answers["repos/sample-org/docs"] = fail("HTTP 404 Not Found")
    code, line, _ = intake(capsys, tmp_path)
    assert code == 3 and "E-ITER-REPO-UNREADABLE" in line and not runs(tmp_path)


def test_live_access_disagreements_are_recorded(world, tmp_path, capsys):
    world.answers["repos/sample-org/web/collaborators/lou-sample/permission"] = (
        gh.Result(0, json.dumps({"permission": "read"}))
    )
    code, _, _ = intake(capsys, tmp_path)
    facts = json.loads(state.open_run(runs(tmp_path)[0]).p("facts.json").read_text())
    assert code == 0 and facts["access_mismatches"] == [
        {"person": "lou", "repository": "WEB", "config": "write", "live": "read"}
    ]
