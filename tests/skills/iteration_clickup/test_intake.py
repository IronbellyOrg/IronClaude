"""The ``intake`` verb of ``scripts/iterclick.py`` (design 6 "S0 in order", 13.3 and 13.6, and 11.3).

Every case runs the verb through ``main`` (``verbs.VerbRunner``) on a made-up planning run, a temporary state root, a
temporary home and project folder, and the fake ClickUp transport, which serves only ``GET /user``, ``GET /list/{id}``,
``GET /team`` and, for an import, ``GET /task/{id}``. The runner asserts after every call that the fake saw no
``POST``, ``PUT`` or ``DELETE``; the cases here also pin the exact set of paths read. The token is a sentinel set inside
the test; no output file or line may hold it. Nothing reaches a real ClickUp, home folder, checkout or state folder.
"""

import json
import re
from contextlib import contextmanager
from pathlib import Path

import pytest
import yaml

from . import planrun
from .fake_clickup import FakeClickUp, Response
from .journal_kit import install_clock
from .loader import load_lib
from .runs import (
    EARLIER_KEY,
    FOUR,
    HANDOFF,
    OWN_KEY,
    THREE,
    WEB,
    entry_four,
    entry_three,
    task_route,
    team_file,
)
from .verbs import NOW, VerbRunner, iterclick, listing

inputs = load_lib("inputs")
state = load_lib("state")

TOKEN = "sentinel-made-up-token"
ITERATION_ID = planrun.ITERATION["id"]
# 2026-12-20 at 10:00 UTC, the due date of the published Iteration 4 (design 13.3)
DUE_MS = 1797760800000
OK_LINE = re.compile(
    r"ITERCLICK intake ok run=icu-sample-iteration-4-\d{8}-\d{4}(-\d+)? "
    r"key=sample-iteration-4 imported=(\d+) skipped=(\d+) unmatched=0 previous=(\S+)"
)


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)
    monkeypatch.setenv("CLICKUP_API_TOKEN", TOKEN)


# ---------------------------------------------------------------- the made-up world
def ana_team(team):
    """The team of ``planrun.SPEC`` (two people, Ana the approver) instead of the Iteration 4 team."""
    team["people"] = {
        "ana": {"clickup_user_id": 9000201, "aliases": ["Ana"]},
        "ben": {"clickup_user_id": 9000202, "aliases": ["Ben"]},
    }
    team["approver"] = team["writer"] = "ana"


def list_body(team, folder_id=None, statuses=None):
    words = (
        [team["status_open"], team["status_closed"]] if statuses is None else statuses
    )
    return {
        "id": team["list_id"],
        "name": "Example list",
        "folder": {"id": folder_id or team["folder_id"]},
        "statuses": [{"status": w, "type": "custom"} for w in words],
    }


def team_body(team, users=None):
    ids = users or [p["clickup_user_id"] for p in team["people"].values()]
    members = [{"user": {"id": uid}} for uid in ids]
    return {"teams": [{"id": team["workspace_id"], "members": members}]}


def good_routes(team):
    writer = team["people"][team["writer"]]["clickup_user_id"]
    return {
        ("GET", "/user"): {"user": {"id": writer}},
        ("GET", "/list/{list_id}"): list_body(team),
        ("GET", "/team"): team_body(team),
    }


class World:
    """A planning run, a team file, a state root and a runner whose fake ClickUp answers like a healthy workspace."""

    def __init__(
        self,
        tmp_path,
        capsys,
        *,
        plan_run=None,
        team=None,
        imports=(),
        receipts=(),
        routes=None,
        agent="project",
        driver="home",
        pointer=False,
    ):
        self.tmp_path = tmp_path
        self.state_root = tmp_path / "state"
        self.state_root.mkdir()
        self.plan_run = plan_run or planrun.build_iteration4_shaped(
            tmp_path / "plan-run"
        )
        self.team = team_file(self.state_root, imports)
        self.team["due_local_time"] = "10:00"
        if team:
            team(self.team)
        self.team_path = tmp_path / "team.json"
        self.team_path.write_text(json.dumps(self.team, indent=2), encoding="utf-8")
        self.config_arg = self.team_path
        if pointer:
            self.config_arg = tmp_path / "pointer.json"
            self.config_arg.write_text(
                json.dumps(
                    {
                        "schema": "iteration-clickup-pointer/1",
                        "config_path": str(self.team_path),
                    }
                ),
                encoding="utf-8",
            )
        found = [inputs.read_receipt(p, WEB) for p in receipts]
        fake = FakeClickUp(
            routes={**good_routes(self.team), **task_route(found), **(routes or {})}
        )
        self.runner = VerbRunner(tmp_path, capsys, fake=fake)
        self.fake = fake
        self.install("agents", f"{self.team['text_worker']}.md", agent)
        self.install("skills", self.team["planning_scripts"], driver)

    def install(self, folder, relative, where):
        """Put a made-up file under ``<where>/.claude/<folder>/``; ``where`` is ``project``, ``home`` or None."""
        if where is None:
            return
        root = {"project": self.runner.project_root, "home": self.runner.home}[where]
        path = root / ".claude" / folder / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        # a made-up driver names the request form of the worker verb, as the real planning driver must
        made_up = 'FORM = ("--step", "--caller-run", "--caller-base", "--caller-config", "--cleanup")\n'
        path.write_text(
            made_up if folder == "skills" else "made up\n", encoding="utf-8"
        )

    def go(self, *extra, config=True):
        argv = ["intake", "--plan-run", str(self.plan_run), "--iteration", ITERATION_ID]
        if config:
            argv += ["--config", str(self.config_arg)]
        return self.runner.run(*argv, *extra)

    @property
    def requests(self):
        return [(r["method"], r["path"]) for r in self.fake.requests]

    @property
    def index(self):
        return self.state_root / "iterations.jsonl"

    def run_dirs(self):
        return sorted(self.state_root.glob("*/runs/*"))

    def only_run(self):
        found = self.run_dirs()
        assert len(found) == 1, found
        return found[0]


def contract_of(plan_run):
    folder = Path(plan_run) / "clickup"
    assert [p.name for p in folder.iterdir()] == ["return-contract.yaml"]
    return yaml.safe_load((folder / "return-contract.yaml").read_text("utf-8"))


def exit_of(code):
    table = json.loads(
        (state.SKILL_BASE / "data" / "error-codes.json").read_text("utf-8")
    )
    return next(c["exit"] for c in table["codes"] if c["code"] == code)


def said(done):
    """``ITERCLICK intake <status> code=<code>``: the extra fields of the line are not compared."""
    return " ".join(done.line.split()[:4])


def no_listing(world):
    """No request of the verb is a listing of tasks (``GET /team/{id}/task``)."""
    assert not [p for _, p in world.requests if re.match(r"^/team/[^/]+/task", p)]


def stopped(
    world, done, code, *, status="stop", worker="failed", reason=None, outcome="stopped"
):
    """A stop with the exact code and exit, its block and its contract row, and no listing made."""
    assert said(done) == f"ITERCLICK intake {status} code={code}"
    assert done.code == exit_of(code)
    assert done.block["stop"] == code and done.block["outcome"] == outcome
    contract = contract_of(world.plan_run)
    assert (contract["worker_status"], contract["reason"]) == (worker, reason or code)
    assert contract["iteration_clickup_return"] == done.block
    no_listing(world)
    assert {m for m, _ in world.requests} <= {"GET"}


def recorded_stop(world, code):
    """A stop after the run folder was made: state.json holds the stop and S0 is not ended; no lock is left."""
    folder = world.only_run()
    current = state.read_state(folder)
    assert current["stop"]["code"] == code and current["stop"]["step"] == "S0"
    assert current["steps"]["S0"]["ended"] is False
    assert not (folder / "run.lock").exists()
    assert not (world.state_root / "writer.lock").exists()
    return folder


def nothing_written(world, before):
    assert listing(world.state_root) == before
    assert world.requests == []


# ---------------------------------------------------------------- a start that goes through
def test_a_start_that_passes_makes_the_run_folder_with_every_s0_file(tmp_path, capsys):
    world = World(tmp_path, capsys)
    done = world.go()
    match = OK_LINE.fullmatch(done.line)
    assert done.code == 0 and match and match.group(2, 3, 4) == ("0", "0", "not-named")
    assert done.block_text == ""  # a start that ends well prints no block
    folder = world.only_run()
    assert folder.parent.parent.name == OWN_KEY and folder.name in done.line
    files = {p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()}
    assert files == {
        "run.lock",
        "state.json",
        "record.md",
        "config.lock.json",
        "facts.json",
        "inputs/plan-projection.json",
        "inputs/previous-projection.json",
    }
    assert {p.name for p in folder.iterdir() if p.is_dir()} == {
        "inputs",
        "live",
        "prompts",
        "status",
    }
    # config.lock.json is a byte copy of the team file
    assert (folder / "config.lock.json").read_bytes() == world.team_path.read_bytes()
    # exactly three reads, all GET, in the order of design 6
    assert world.requests == [
        ("GET", "/user"),
        ("GET", f"/list/{world.team['list_id']}"),
        ("GET", "/team"),
    ]
    assert not (world.state_root / "writer.lock").exists()
    assert not (world.plan_run / "clickup").exists()  # no contract before finish


def test_the_run_records_s0_ended_its_files_and_the_lock_it_made(tmp_path, capsys):
    world = World(tmp_path, capsys)
    world.go()
    folder = world.only_run()
    current = state.read_state(folder)
    plan = json.loads((folder / "inputs" / "plan-projection.json").read_text("utf-8"))
    assert (current["form"], current["iteration_key"], current["stop"]) == (
        "plan-run",
        OWN_KEY,
        None,
    )
    assert current["plan_hash"] == plan["plan_hash"] == inputs.plan_hash(world.plan_run)
    step = current["steps"]["S0"]
    assert step["ended"] is True
    assert set(step["outputs"]) == {
        "config.lock.json",
        "facts.json",
        "inputs/plan-projection.json",
        "inputs/previous-projection.json",
    }
    assert "intake ok step=S0" in (folder / "record.md").read_text("utf-8")
    held = json.loads((folder / "run.lock").read_text("utf-8"))
    assert (held["verb"], held["form"], held["run"]) == (
        "intake",
        "plan-run",
        folder.name,
    )
    assert json.loads(
        (folder / "inputs" / "previous-projection.json").read_text("utf-8")
    ) == {
        "v": 1,
        "handoff": None,
        "stories": [],
        "bare_files": [],
        "warnings": [],
    }


def test_facts_hold_what_s0_found(tmp_path, capsys):
    world = World(tmp_path, capsys)
    world.go()
    facts = json.loads((world.only_run() / "facts.json").read_text("utf-8"))
    writer = world.team["people"][world.team["writer"]]["clickup_user_id"]
    assert facts["flags"] == {
        "plan_run": str(world.plan_run),
        "iteration": ITERATION_ID,
        "previous": None,
        "config": str(world.team_path),
    }
    assert facts["team_file"] == {
        "path": str(world.team_path),
        "pointer": None,
        "sha256": state.sha256(world.team_path),
    }
    assert facts["state_root"] == str(world.state_root.resolve())
    assert facts["token_user_id"] == writer
    assert facts["list"] == {
        "id": world.team["list_id"],
        "name": "Example list",
        "folder_id": world.team["folder_id"],
        "statuses": ["to do", "Closed"],
        "department_on_list": None,
    }
    assert facts["roster"] == sorted(
        p["clickup_user_id"] for p in world.team["people"].values()
    )
    assert facts["plan"] == {
        "run_dir": str(world.plan_run),
        "plan_hash": inputs.plan_hash(world.plan_run),
    }
    assert facts["iteration"] == {
        "id": ITERATION_ID,
        "key": OWN_KEY,
        "title": planrun.ITERATION["title"],
        "start": planrun.ITERATION["start"],
        "end": planrun.ITERATION["end"],
        "time_zone": "UTC",
        "due_ms": facts["iteration"]["due_ms"],
    }
    assert facts["previous"]["from"] == "not-named" and facts["env_differs"] == []
    assert facts["at"] == "2026-12-11T14:40:00Z" and NOW == 1_797_000_000.0


def test_a_pointer_file_is_followed_and_the_copy_is_of_the_target(tmp_path, capsys):
    world = World(tmp_path, capsys, pointer=True)
    assert world.go().code == 0
    folder = world.only_run()
    assert (folder / "config.lock.json").read_bytes() == world.team_path.read_bytes()
    facts = json.loads((folder / "facts.json").read_text("utf-8"))
    assert facts["team_file"]["path"] == str(world.team_path)
    assert facts["team_file"]["pointer"] == str(world.config_arg)
    assert facts["flags"]["config"] == str(world.config_arg)


@pytest.mark.parametrize("where", ["project", "home"])
def test_the_worker_agent_counts_in_either_of_its_two_places(tmp_path, capsys, where):
    assert World(tmp_path, capsys, agent=where).go().code == 0


def test_the_planning_driver_counts_only_under_the_home(tmp_path, capsys):
    assert World(tmp_path, capsys, driver="home").go().code == 0


def test_a_planning_driver_in_the_project_folder_is_never_used(tmp_path, capsys):
    # the worker request runs the driver with the user's privileges, so a project folder cannot supply it
    world = World(tmp_path, capsys, driver="project")
    before = listing(world.state_root)
    done = world.go()
    assert "missing=planning-driver" in done.line
    stopped(world, done, "E-CLK-NEEDS-PLAN-SKILL")
    nothing_written(world, before)


def test_env_differs_names_the_variables_that_are_set_and_differ_and_never_their_values(
    tmp_path, capsys, monkeypatch
):
    world = World(tmp_path, capsys)
    monkeypatch.setenv("CLICKUP_WORKSPACE_ID", "someone-elses-workspace")
    monkeypatch.setenv("CLICKUP_LIST_IDS", f" {world.team['list_id']} ")  # the same
    monkeypatch.setenv("CLICKUP_MAX_PAGES", "7")
    world.go()
    text = (world.only_run() / "facts.json").read_text("utf-8")
    assert json.loads(text)["env_differs"] == [
        "CLICKUP_WORKSPACE_ID",
        "CLICKUP_MAX_PAGES",
    ]
    assert "someone-elses-workspace" not in text and '"7"' not in text


# ---------------------------------------------------------------- the due date (design 13.3)
def due_world(tmp_path, capsys, end, zone, due, start="2026-12-07"):
    iteration = {**planrun.ITERATION, "start": start, "end": end}
    run = planrun.build_planning_run(tmp_path / "plan-run", planrun.SPEC, iteration)
    planrun.edit_json(run, "config.lock.json", lambda d: d.update(time_zone=zone))

    def team(config):
        ana_team(config)
        config["due_local_time"] = due

    return World(tmp_path, capsys, plan_run=run, team=team)


def due_in_facts(world):
    return json.loads((world.only_run() / "facts.json").read_text("utf-8"))[
        "iteration"
    ]["due_ms"]


def test_the_due_date_of_2026_12_20_at_10_00_utc_is_1797760800000(tmp_path, capsys):
    world = due_world(tmp_path, capsys, "2026-12-20", "UTC", "10:00")
    assert world.go().code == 0
    assert due_in_facts(world) == DUE_MS


def test_the_due_date_of_2026_12_20_at_04_00_in_chicago_is_the_same_moment(
    tmp_path, capsys
):
    world = due_world(tmp_path, capsys, "2026-12-20", "America/Chicago", "04:00")
    assert world.go().code == 0
    assert due_in_facts(world) == DUE_MS


@pytest.mark.parametrize(
    ("end", "due", "why"),
    [
        ("2027-03-14", "02:30", "a time the clock change skips"),
        ("2027-11-07", "01:30", "a time that occurs twice"),
    ],
)
def test_a_daylight_saving_gap_or_overlap_time_is_refused_naming_due_local_time(
    tmp_path, capsys, end, due, why
):
    world = due_world(tmp_path, capsys, end, "America/Chicago", due, start="2027-03-01")
    done = world.go()
    assert said(done) == "ITERCLICK intake stop code=E-CLK-CONFIG-INVALID", why
    assert "key=due_local_time" in done.line
    stopped(world, done, "E-CLK-CONFIG-INVALID")
    recorded_stop(world, "E-CLK-CONFIG-INVALID")
    assert not (world.only_run() / "inputs" / "plan-projection.json").exists()


def test_the_time_next_to_a_clock_change_is_not_refused(tmp_path, capsys):
    world = due_world(
        tmp_path, capsys, "2027-03-14", "America/Chicago", "03:30", "2027-03-01"
    )
    assert world.go().code == 0
    assert due_in_facts(world) == 1_805_013_000_000  # 03:30 CDT is 08:30 UTC


def test_due_ms_reads_the_zone_and_refuses_an_unknown_one():
    assert iterclick.due_ms("2026-12-20", "10:00", "UTC") == DUE_MS
    assert iterclick.due_ms("2026-12-20", "04:00", "America/Chicago") == DUE_MS
    for zone in ("Nowhere/Place", "America", "../etc/passwd"):
        with pytest.raises(inputs.InputError) as caught:
            iterclick.due_ms("2026-12-20", "10:00", zone)
        assert caught.value.code == "E-CLK-PLAN-SHAPE"


# ---------------------------------------------------------------- one case per S0 stop
def test_no_team_file_is_config_missing_and_the_contract_is_skipped(tmp_path, capsys):
    world = World(tmp_path, capsys)
    world.team_path.unlink()
    before = listing(world.state_root)
    done = world.go()
    stopped(
        world, done, "E-CLK-CONFIG-MISSING", reason="config_missing", outcome="skipped"
    )
    nothing_written(world, before)


def test_the_default_team_file_path_is_looked_for_in_the_given_home(tmp_path, capsys):
    world = World(tmp_path, capsys)
    done = world.go(config=False)
    stopped(
        world, done, "E-CLK-CONFIG-MISSING", reason="config_missing", outcome="skipped"
    )
    assert (world.runner.home / ".config").exists() is False  # nothing was made there


def test_a_team_file_that_breaks_a_rule_is_config_invalid_naming_the_key(
    tmp_path, capsys
):
    world = World(tmp_path, capsys, team=lambda t: t.update(priority=9))
    before = listing(world.state_root)
    done = world.go()
    assert "key=priority" in done.line
    stopped(world, done, "E-CLK-CONFIG-INVALID")
    nothing_written(world, before)


def test_no_token_is_a_skipped_contract(tmp_path, capsys, monkeypatch):
    world = World(tmp_path, capsys)
    monkeypatch.delenv("CLICKUP_API_TOKEN")
    before = listing(world.state_root)
    done = world.go()
    stopped(world, done, "E-CLK-NO-TOKEN", reason="no_token", outcome="skipped")
    nothing_written(world, before)
    monkeypatch.setenv("CLICKUP_API_TOKEN", "   ")  # only blanks is not a token
    assert said(world.go()) == "ITERCLICK intake stop code=E-CLK-NO-TOKEN"


def test_no_copy_of_the_worker_agent_is_needs_plan_skill(tmp_path, capsys):
    world = World(tmp_path, capsys, agent=None)
    before = listing(world.state_root)
    done = world.go()
    assert "missing=worker-agent" in done.line
    stopped(world, done, "E-CLK-NEEDS-PLAN-SKILL")
    nothing_written(world, before)


def test_no_planning_driver_is_needs_plan_skill(tmp_path, capsys):
    world = World(tmp_path, capsys, driver=None)
    before = listing(world.state_root)
    done = world.go()
    assert "missing=planning-driver" in done.line
    stopped(world, done, "E-CLK-NEEDS-PLAN-SKILL")
    nothing_written(world, before)


def test_the_lookups_read_the_given_folders_and_not_the_working_directory(
    tmp_path, capsys, monkeypatch
):
    world = World(tmp_path, capsys, agent=None, driver=None)
    # a checkout-style .claude in the working directory must not satisfy the lookup
    cwd = tmp_path / "cwd"
    (cwd / ".claude" / "agents").mkdir(parents=True)
    (cwd / ".claude" / "agents" / f"{world.team['text_worker']}.md").write_text(
        "x", "utf-8"
    )
    monkeypatch.chdir(cwd)
    assert said(world.go()) == "ITERCLICK intake stop code=E-CLK-NEEDS-PLAN-SKILL"


def test_a_planning_run_that_fails_the_intake_test_is_plan_not_ready(tmp_path, capsys):
    world = World(tmp_path, capsys)
    planrun.edit_json(
        world.plan_run, "plan/map.json", lambda d: d.update(note="x"), approve=False
    )
    before = listing(world.state_root)
    done = world.go()
    assert "detail=plan_approved" in done.line
    stopped(world, done, "E-CLK-PLAN-NOT-READY")
    nothing_written(world, before)


def test_a_planning_file_with_an_unknown_shape_is_plan_shape(tmp_path, capsys):
    world = World(tmp_path, capsys)
    planrun.edit_json(
        world.plan_run, "plan/map.json", lambda d: d.update(schema="other/9")
    )
    before = listing(world.state_root)
    stopped(world, world.go(), "E-CLK-PLAN-SHAPE")
    nothing_written(world, before)


def test_a_planning_run_with_no_end_date_is_no_due_date_after_the_intake_test_passed(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    planrun.edit_json(world.plan_run, "facts.json", lambda d: d["iteration"].pop("end"))
    assert (
        inputs.intake_test(world.plan_run, ITERATION_ID) is None
    )  # the test accepts it
    before = listing(world.state_root)
    stopped(world, world.go(), "E-CLK-NO-DUE-DATE")
    nothing_written(world, before)


def test_the_planning_run_of_another_iteration_is_plan_not_ready(tmp_path, capsys):
    world = World(tmp_path, capsys)
    done = world.runner.run(
        "intake", "--plan-run", str(world.plan_run), "--iteration", "someone-else",
        "--config", str(world.team_path),
    )  # fmt: skip
    assert "detail=iteration_agrees" in done.line
    assert said(done) == "ITERCLICK intake stop code=E-CLK-PLAN-NOT-READY"


@pytest.mark.parametrize("fault", ["missing", "inside a checkout"])
def test_an_unusable_state_root_is_state_invalid_and_nothing_is_read(
    tmp_path, capsys, fault
):
    def team(config):
        if fault == "missing":
            config["state_root"] = str(tmp_path / "no-such-folder")
        else:
            (tmp_path / "checkout" / ".git").mkdir(parents=True)
            (tmp_path / "checkout" / "state").mkdir()
            config["state_root"] = str(tmp_path / "checkout" / "state")

    world = World(tmp_path, capsys, team=team)
    done = world.go()
    stopped(world, done, "E-CLK-STATE-INVALID")
    assert world.requests == []
    assert not list(tmp_path.glob("checkout/state/*"))


def test_a_401_on_the_user_read_is_auth(tmp_path, capsys):
    world = World(
        tmp_path, capsys, routes={("GET", "/user"): Response({"err": "no"}, 401)}
    )
    done = world.go()
    stopped(world, done, "E-CLK-AUTH")
    assert world.requests == [("GET", "/user")]
    recorded_stop(world, "E-CLK-AUTH")


def test_a_token_user_who_is_not_the_writer_is_writer(tmp_path, capsys):
    world = World(
        tmp_path, capsys, routes={("GET", "/user"): {"user": {"id": 9000202}}}
    )
    done = world.go()
    stopped(world, done, "E-CLK-WRITER")
    assert world.requests == [("GET", "/user")]  # before the list and before any import
    folder = recorded_stop(world, "E-CLK-WRITER")
    assert not (folder / "inputs" / "plan-projection.json").exists()


def test_a_list_in_another_folder_is_list(tmp_path, capsys):
    world = World(tmp_path, capsys)
    world.fake.routes[("GET", "/list/{list_id}")] = list_body(
        world.team, folder_id="9009999"
    )
    done = world.go()
    stopped(world, done, "E-CLK-LIST")
    recorded_stop(world, "E-CLK-LIST")


def test_a_list_that_cannot_be_read_is_list(tmp_path, capsys):
    world = World(
        tmp_path, capsys, routes={("GET", "/list/{list_id}"): Response({}, 404)}
    )
    stopped(world, world.go(), "E-CLK-LIST")


def test_a_status_closed_word_the_list_lacks_is_config_invalid_naming_the_key(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    world.fake.routes[("GET", "/list/{list_id}")] = list_body(
        world.team, statuses=["to do", "done"]
    )
    done = world.go()
    assert "key=status_closed" in done.line
    stopped(world, done, "E-CLK-CONFIG-INVALID")
    assert ("GET", "/team") not in world.requests
    recorded_stop(world, "E-CLK-CONFIG-INVALID")


def test_a_status_open_word_the_list_lacks_is_config_invalid_naming_the_key(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    world.fake.routes[("GET", "/list/{list_id}")] = list_body(
        world.team, statuses=["Closed"]
    )
    assert "key=status_open" in world.go().line


def test_a_person_with_a_task_whose_user_id_is_not_on_the_roster_is_config_invalid(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    wren = world.team["people"]["wren"]["clickup_user_id"]
    others = [
        p["clickup_user_id"]
        for p in world.team["people"].values()
        if p["clickup_user_id"] != wren
    ]
    world.fake.routes[("GET", "/team")] = team_body(world.team, users=others)
    done = world.go()
    assert "key=people.wren.clickup_user_id" in done.line
    stopped(world, done, "E-CLK-CONFIG-INVALID")
    recorded_stop(world, "E-CLK-CONFIG-INVALID")


def test_a_roster_the_workspace_does_not_give_is_config_invalid_naming_workspace_id(
    tmp_path, capsys
):
    world = World(tmp_path, capsys, routes={("GET", "/team"): {"teams": []}})
    assert "key=workspace_id" in world.go().line


def test_a_wrong_approver_is_config_invalid_naming_approver(tmp_path, capsys):
    world = World(tmp_path, capsys, team=lambda t: t.update(approver="rhea"))
    done = world.go()
    assert "key=approver" in done.line
    stopped(world, done, "E-CLK-CONFIG-INVALID")
    recorded_stop(world, "E-CLK-CONFIG-INVALID")


def test_a_person_with_a_task_and_no_people_entry_is_config_invalid_naming_the_key(
    tmp_path, capsys
):
    def team(config):
        del config["people"]["wren"]

    world = World(tmp_path, capsys, team=team)
    done = world.go()
    assert "key=people.wren" in done.line and "clickup_user_id" not in done.line
    stopped(world, done, "E-CLK-CONFIG-INVALID")
    recorded_stop(world, "E-CLK-CONFIG-INVALID")


def test_a_second_key_waits_with_a_partial_contract_and_makes_no_run_folder(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    other = {
        "id": "other-id",
        "title": "Iteration 4",
        "start": "2026-11-02",
        "end": "2026-11-13",
    }
    state.iteration_key(world.state_root, other, "sample")
    before = listing(world.state_root)
    index = world.index.read_bytes()
    done = world.go()
    assert said(done) == "ITERCLICK intake wait code=E-CLK-ITERATION-KEY"
    assert done.code == exit_of("E-CLK-ITERATION-KEY") == 5
    assert listing(world.state_root) == before and world.index.read_bytes() == index
    assert world.run_dirs() == [] and world.requests == []
    contract = contract_of(world.plan_run)
    assert contract["worker_status"] == "partial" and contract["reason"] is None
    assert contract["report_path"] is None
    block = done.block
    ruling = f"iteration-key {ITERATION_ID} {OWN_KEY}"
    assert block["waits"] == ["iteration-key ruling"] and block["run"] is None
    assert ruling in block["escalations"][0] and ruling in block["next"]
    assert contract["iteration_clickup_return"] == block
    assert not (world.state_root / "writer.lock").exists()


def test_a_missing_previous_mapping_is_previous_missing_and_the_run_stops_recorded(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    earlier = {
        "id": "earlier",
        "title": "Iteration 3",
        "start": "2026-11-02",
        "end": "2026-11-13",
    }
    state.iteration_key(
        world.state_root, earlier, "sample"
    )  # in the index, no mapping.json
    done = world.go()
    assert "iteration=sample-iteration-3" in done.line
    stopped(world, done, "E-CLK-PREVIOUS-MISSING")
    recorded_stop(world, "E-CLK-PREVIOUS-MISSING")


def test_a_previous_folder_no_entry_names_is_previous_missing(tmp_path, capsys):
    world = World(tmp_path, capsys)
    done = world.go("--previous", str(tmp_path / "nobody-names-this"))
    stopped(world, done, "E-CLK-PREVIOUS-MISSING")
    recorded_stop(world, "E-CLK-PREVIOUS-MISSING")


def test_an_earlier_iteration_with_no_handoff_on_record_is_previous_missing(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    earlier = {
        "id": "earlier",
        "title": "Iteration 3",
        "start": "2026-11-02",
        "end": "2026-11-13",
    }
    state.iteration_key(world.state_root, earlier, "sample")  # handoff None
    folder = world.state_root / EARLIER_KEY
    folder.mkdir()
    (folder / "mapping.json").write_text(
        json.dumps({"schema": state.MAP_SCHEMA}), "utf-8"
    )
    stopped(world, world.go(), "E-CLK-PREVIOUS-MISSING")


def test_a_ruling_by_someone_who_is_not_the_approver_is_refused_and_writes_nothing(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    other = {
        "id": "other-id",
        "title": "Iteration 4",
        "start": "2026-11-02",
        "end": "2026-11-13",
    }
    state.iteration_key(world.state_root, other, "sample")
    before = listing(world.state_root)
    done = world.go(
        "--ruling", f"iteration-key {ITERATION_ID} {OWN_KEY}", "--source", "yes, that one",
        "--by", "rhea", "--channel", "chat", "--at", "2026-12-11T10:00:00Z",
    )  # fmt: skip
    stopped(world, done, "E-CLK-APPROVAL-REFUSED")
    assert listing(world.state_root) == before and world.run_dirs() == []


def test_a_ruling_from_the_approver_binds_the_key_and_the_run_goes_on(tmp_path, capsys):
    world = World(tmp_path, capsys)
    other = {
        "id": "other-id",
        "title": "Iteration 4",
        "start": "2026-11-02",
        "end": "2026-11-13",
    }
    state.iteration_key(world.state_root, other, "sample")
    done = world.go(
        "--ruling", f"iteration-key {ITERATION_ID} {OWN_KEY}", "--source", "yes, that one",
        "--by", "ceri", "--channel", "chat", "--at", "2026-12-11T10:00:00Z",
        "--previous", "none",
    )  # fmt: skip
    assert OK_LINE.fullmatch(done.line) and done.code == 0
    last = [json.loads(x) for x in world.index.read_text("utf-8").splitlines()][-1]
    assert (last["ev"], last["iteration_id"], last["key"]) == (
        "iteration-key",
        ITERATION_ID,
        OWN_KEY,
    )
    assert (last["quoted"], last["by"], last["channel"]) == (
        "yes, that one",
        "ceri",
        "chat",
    )
    assert world.only_run().parent.parent.name == OWN_KEY


def test_words_that_hold_the_token_are_refused_and_never_reach_a_file(tmp_path, capsys):
    world = World(tmp_path, capsys)
    other = {
        "id": "other-id",
        "title": "Iteration 4",
        "start": "2026-11-02",
        "end": "2026-11-13",
    }
    state.iteration_key(world.state_root, other, "sample")
    before = listing(world.state_root)
    done = world.go(
        "--ruling", f"iteration-key {ITERATION_ID} {OWN_KEY}", "--source", f"yes {TOKEN}",
        "--by", "ceri", "--channel", "chat", "--at", "2026-12-11T10:00:00Z",
        "--previous", "none",
    )  # fmt: skip
    stopped(world, done, "E-CLK-APPROVAL-REFUSED")
    assert TOKEN not in done.out + done.err
    assert listing(world.state_root) == before and world.run_dirs() == []
    for path in tmp_path.rglob("*"):
        if path.is_file() and path != world.team_path:
            assert TOKEN.encode() not in path.read_bytes(), path


def test_a_planning_driver_without_the_worker_form_is_needs_plan_skill(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    driver = world.runner.home / ".claude" / "skills" / world.team["planning_scripts"]
    driver.write_text(
        "# a worker verb with other flags: --run --wave\n", encoding="utf-8"
    )
    before = listing(world.state_root)
    done = world.go()
    assert "missing=worker-form" in done.line
    stopped(world, done, "E-CLK-NEEDS-PLAN-SKILL")
    nothing_written(world, before)


# ---------------------------------------------------------------- the locks
def test_a_writer_lock_held_by_another_run_stops_the_start_and_is_left_as_found(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    state.lock(
        world.state_root / "writer.lock", {"run": "icu-other-run", "verb": "derive"}
    )
    held = (world.state_root / "writer.lock").read_bytes()
    done = world.go()
    stopped(world, done, "E-CLK-RUN-LOCKED")
    assert (world.state_root / "writer.lock").read_bytes() == held
    assert world.run_dirs() == [] and not world.index.exists() and world.requests == []


def test_a_start_whose_run_folder_is_held_by_another_run_stops_and_leaves_its_lock(
    tmp_path, capsys, monkeypatch
):
    world = World(tmp_path, capsys)
    assert (
        world.go().code == 0
    )  # a first run, whose run.lock is held (its invocation is not over)
    first = world.only_run()
    lock = (first / "run.lock").read_bytes()
    snapshot = (first / "state.json").read_bytes(), (first / "record.md").read_bytes()
    index = world.index.read_bytes()
    monkeypatch.setattr(
        state, "make_run_id", lambda *args, **kw: first.name
    )  # the same run id
    done = world.go()
    assert said(done) == "ITERCLICK intake stop code=E-CLK-RUN-LOCKED"
    assert (first / "run.lock").read_bytes() == lock
    assert (
        (first / "state.json").read_bytes(),
        (first / "record.md").read_bytes(),
    ) == snapshot
    assert world.index.read_bytes() == index and world.run_dirs() == [first]
    assert not (world.state_root / "writer.lock").exists()


def test_a_run_lock_the_verb_did_not_make_is_never_removed_by_it(
    tmp_path, capsys, monkeypatch
):
    world = World(tmp_path, capsys)
    assert world.go().code == 0
    first = world.only_run()
    lock = (first / "run.lock").read_bytes()
    # the made folder comes back as the new run's folder: taking its run.lock fails and is a stop
    monkeypatch.setattr(state, "new_run", lambda *args, **kw: first)
    done = world.go()
    assert said(done) == "ITERCLICK intake stop code=E-CLK-RUN-LOCKED"
    assert (first / "run.lock").read_bytes() == lock
    assert (
        state.read_state(first)["stop"] is None
    )  # the held run's state was not touched


def test_the_run_lock_stays_after_a_start_that_ends_well_and_goes_after_a_stop(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    world.go()
    assert (
        world.only_run() / "run.lock"
    ).is_file()  # the invocation goes on to the next verb
    (tmp_path / "again").mkdir()
    refused = World(
        tmp_path / "again", capsys, routes={("GET", "/user"): Response({}, 401)}
    )
    refused.go()
    assert not (refused.only_run() / "run.lock").exists()


def test_import_runs_inside_the_verbs_own_writer_lock_and_the_lock_is_never_nested(
    tmp_path, capsys, monkeypatch
):
    world = World(tmp_path, capsys, imports=[entry_four()], receipts=[FOUR])
    entries, holds = [], []
    real_lock, real_import = state.writer_lock, iterclick.import_receipts

    @contextmanager
    def spy(state_root, run_id, verb):
        entries.append((run_id, verb, (Path(state_root) / "writer.lock").exists()))
        with real_lock(state_root, run_id, verb) as owner:
            yield owner

    def import_spy(ctx, config, plan, own, state_root):
        held = json.loads((state_root / "writer.lock").read_text("utf-8"))
        holds.append((held["run"], held["verb"]))
        return real_import(ctx, config, plan, own, state_root)

    monkeypatch.setattr(state, "writer_lock", spy)
    monkeypatch.setattr(iterclick, "import_receipts", import_spy)
    done = world.go()
    assert OK_LINE.fullmatch(done.line)
    run_id = world.only_run().name
    # two holds, one after the other: the first fixes the key and makes the folder, the second imports
    assert entries == [(None, "intake", False), (run_id, "intake", False)]
    assert holds == [(run_id, "intake")]
    assert not (world.state_root / "writer.lock").exists()


def test_s0_is_recorded_ended_only_after_the_import_step_has_run(
    tmp_path, capsys, monkeypatch
):
    world = World(tmp_path, capsys, imports=[entry_four()], receipts=[FOUR])

    def crash(*args, **kwargs):
        raise RuntimeError("the host went down")

    monkeypatch.setattr(iterclick, "import_receipts", crash)
    done = world.go()
    assert (done.code, done.line) == (1, "ITERCLICK intake stop reason=unexpected")
    folder = world.only_run()
    current = state.read_state(folder)
    assert current["steps"]["S0"]["ended"] is False and "intake ok" not in (
        folder / "record.md"
    ).read_text("utf-8")
    assert (
        not (folder / "run.lock").exists()
        and not (world.state_root / "writer.lock").exists()
    )
    assert (
        folder / "inputs" / "plan-projection.json"
    ).is_file()  # written before the import step


# ---------------------------------------------------------------- imports and the previous iteration
def test_both_receipts_import_and_the_earlier_iteration_becomes_the_previous_one(
    tmp_path, capsys
):
    world = World(
        tmp_path,
        capsys,
        imports=[entry_three(), entry_four()],
        receipts=[THREE, FOUR],
    )
    done = world.go()
    match = OK_LINE.fullmatch(done.line)
    assert done.code == 0 and match.group(2, 3, 4) == ("20", "0", "index")
    folder = world.only_run()
    assert [e["iteration_id"] for e in state.read_index(world.state_root)] == [
        ITERATION_ID,
        "iter-three",
    ]
    assert (world.state_root / OWN_KEY / "mapping.json").is_file()
    assert (world.state_root / EARLIER_KEY / "mapping.json").is_file()
    facts = json.loads((folder / "facts.json").read_text("utf-8"))
    assert facts["previous"] == {
        "from": "index",
        "iteration_id": "iter-three",
        "key": EARLIER_KEY,
        "handoff": str(HANDOFF / "iteration-3"),
    }
    projection = json.loads(
        (folder / "inputs" / "previous-projection.json").read_text("utf-8")
    )
    assert (
        projection["handoff"] == str(HANDOFF / "iteration-3") and projection["stories"]
    )
    assert any(
        s["clickup_id"] for s in projection["stories"]
    )  # joined to the previous items
    paths = [p for _, p in world.requests]
    assert paths[:3] == ["/user", f"/list/{world.team['list_id']}", "/team"]
    assert len(paths) == 3 + 20 and all(p.startswith("/task/") for p in paths[3:])
    assert {m for m, _ in world.requests} == {"GET"}


def test_a_second_start_imports_nothing_and_makes_its_own_run_folder(tmp_path, capsys):
    world = World(tmp_path, capsys, imports=[entry_four()], receipts=[FOUR])
    assert OK_LINE.fullmatch(world.go().line).group(2, 3) == ("17", "0")
    journal_bytes = (world.state_root / OWN_KEY / "journal.jsonl").read_bytes()
    index = world.index.read_bytes()
    reads = len(world.requests)
    done = world.go()
    assert OK_LINE.fullmatch(done.line).group(2, 3) == ("0", "17")
    assert (world.state_root / OWN_KEY / "journal.jsonl").read_bytes() == journal_bytes
    assert world.index.read_bytes() == index
    assert len(world.requests) == reads + 3  # the three S0 reads, no task read again
    assert len(world.run_dirs()) == 2 and done.line.split()[3].endswith("-2")


def test_the_previous_folder_a_flag_names_is_found_through_an_import(tmp_path, capsys):
    world = World(
        tmp_path, capsys, imports=[entry_three(), entry_four()], receipts=[THREE, FOUR]
    )
    done = world.go("--previous", str(HANDOFF / "iteration-3"))
    assert OK_LINE.fullmatch(done.line).group(4) == "flag"


def test_previous_none_is_recorded_as_none_and_projects_nothing(tmp_path, capsys):
    world = World(
        tmp_path, capsys, imports=[entry_three(), entry_four()], receipts=[THREE, FOUR]
    )
    done = world.go("--previous", "none")
    assert OK_LINE.fullmatch(done.line).group(4) == "none"
    facts = json.loads((world.only_run() / "facts.json").read_text("utf-8"))
    assert facts["previous"] == {"from": "none", "iteration_id": None, "key": None}
    projection = json.loads(
        (world.only_run() / "inputs" / "previous-projection.json").read_text("utf-8")
    )
    assert projection["stories"] == [] and projection["handoff"] is None


def test_no_flag_and_no_earlier_iteration_is_recorded_as_not_named_with_the_two_commands(
    tmp_path, capsys
):
    world = World(tmp_path, capsys)
    assert OK_LINE.fullmatch(world.go().line).group(4) == "not-named"
    facts = json.loads((world.only_run() / "facts.json").read_text("utf-8"))
    said_text = facts["previous"]["escalation"]
    command = (
        f"/sc:iteration-clickup --plan-run {world.plan_run} --iteration {ITERATION_ID}"
    )
    assert (
        f"--config {world.team_path}" in said_text
        and "--previous <handoff folder>" in said_text
    )
    assert said_text.count("--previous") == 2 and "--previous none" in said_text
    assert command in said_text


# ---------------------------------------------------------------- the token and the reads
def test_only_get_requests_are_made_and_no_file_or_line_holds_the_token(
    tmp_path, capsys
):
    world = World(
        tmp_path, capsys, imports=[entry_three(), entry_four()], receipts=[THREE, FOUR]
    )
    done = world.go()
    assert done.code == 0
    assert {r["method"] for r in world.fake.requests} == {"GET"}
    assert world.fake.writes() == []
    assert all(r["has_auth"] for r in world.fake.requests)
    assert TOKEN not in done.out and TOKEN not in done.err
    for path in tmp_path.rglob("*"):
        if path.is_file():
            assert TOKEN.encode() not in path.read_bytes(), path


def test_a_stop_after_the_run_folder_was_made_holds_no_token_either(tmp_path, capsys):
    world = World(tmp_path, capsys, routes={("GET", "/user"): {"user": {"id": 1}}})
    done = world.go()
    assert said(done) == "ITERCLICK intake stop code=E-CLK-WRITER"
    assert TOKEN not in done.out + done.err
    for path in tmp_path.rglob("*"):
        if path.is_file():
            assert TOKEN.encode() not in path.read_bytes(), path


def test_the_intake_never_gives_the_client_a_write_entry():
    source = Path(iterclick.__file__).read_text("utf-8")
    assert ".allow(" not in source
