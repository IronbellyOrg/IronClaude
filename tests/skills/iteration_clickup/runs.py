"""A made-up run folder for the verbs that start after ``intake``. Not a test module.

``make_import_run`` builds what ``intake`` would have left for the ``import`` verb, without running ``intake``: a state
root with the run's own iteration in ``iterations.jsonl``, the run folder (through ``lib/state.py``), ``facts.json``,
``config.lock.json`` (a copy of a valid team file whose ``receipt_imports`` the caller chooses) and
``inputs/plan-projection.json``. ``task_route`` is the fake ClickUp's answer to ``GET /task/{id}``: it serves every item of
the receipts it is given as a live task, assigned to the user id of the person its receipt names. Every id, name and path
is made up; the folders are written under the caller's folder.
"""

import json
from pathlib import Path

from . import planrun
from .fake_clickup import Response
from .loader import FIXTURES, load_lib

inputs = load_lib("inputs")
state = load_lib("state")

TEAM = "sample"
OWN_KEY = "sample-iteration-4"
EARLIER_KEY = "sample-iteration-3"
RUN_ID = f"icu-{OWN_KEY}-20261214-0930"
WEB = "sample-org/web"
RECEIPTS = FIXTURES / "receipts"
HANDOFF = FIXTURES / "handoff"
THREE = RECEIPTS / "iteration3-shape.json"
FOUR = RECEIPTS / "iteration4-shape.json"
LEFT_USER = 9000299  # a ClickUp user who is in no team file

# the planning name first, then the team file's aliases; the user ids are made up
NAMES = {
    "ceri": (9000201, ["Ceri", "Ceri Dunmore"]),
    "rhea": (9000202, ["Rhea", "Rhea Marsh"]),
    "wren": (9000203, ["Wren"]),
    "omar": (9000204, ["Omar", "Omar Tolliver", "omar-ib"]),
}


def entry_four(path=FOUR, handoff=HANDOFF / "iteration-4"):
    """The ``receipt_imports`` entry of the Iteration 4 shaped receipt: the run's own iteration."""
    it = planrun.ITERATION
    return {
        "path": str(path),
        "iteration_id": it["id"],
        "title": it["title"],
        "start": it["start"],
        "end": it["end"],
        "handoff": str(handoff),
    }


def entry_three(path=THREE, handoff=HANDOFF / "iteration-3"):
    """The entry of the Iteration 3 shaped receipt: an earlier iteration whose bare numbers take ``default_repo``."""
    return {
        "path": str(path),
        "iteration_id": "iter-three",
        "title": "Iteration 3",
        "start": "2026-12-21",
        "end": "2027-01-01",
        "handoff": str(handoff),
        "default_repo": WEB,
    }


def team_file(state_root, imports=()):
    """A valid team file: the fixture one with these people, this state root and these imports."""
    team = json.loads((FIXTURES / "config" / "team-full.json").read_text("utf-8"))
    team["approver"] = team["writer"] = "ceri"
    team["people"] = {
        pid: {"clickup_user_id": uid, "aliases": names[1:] if pid != "omar" else names}
        for pid, (uid, names) in NAMES.items()
    }
    team["state_root"] = str(state_root)
    team["receipt_imports"] = list(imports)
    return team


def user_id(name):
    """The made-up ClickUp user id of a name a receipt holds (a person who left gets ``LEFT_USER``)."""
    want = " ".join(name.split()).casefold()
    for uid, names in NAMES.values():
        if want in {n.casefold() for n in names}:
            return uid
    return LEFT_USER


def task_of(entry, **change):
    """One receipt item as ClickUp would answer ``GET /task/{id}``."""
    task = {
        "id": entry["clickup_id"],
        "name": entry["name"],
        "markdown_description": f"The text of {entry['clickup_id']}.",
        "assignees": [{"id": user_id(n)} for n in entry["assignees"]],
        "parent": entry["parent"],
        "url": entry["url"],
        "due_date": "1798000000000",
    }
    return {**task, **change}


def task_route(receipts, overrides=None):
    """The callable route of ``FakeClickUp`` for ``("GET", "/task/{task_id}")``.

    ``overrides`` maps a task id to a ``Response`` (a 404, a 500) or to a dict of fields that change the task."""
    entries = {e["clickup_id"]: e for r in receipts for e in r["entries"]}
    overrides = overrides or {}

    def answer(request):
        task_id = request["path"].rsplit("/", 1)[1]
        change = overrides.get(task_id)
        if isinstance(change, Response):
            return change
        if task_id not in entries:
            return Response({"err": "Task not found"}, 404)
        return task_of(entries[task_id], **(change or {}))

    return {("GET", "/task/{task_id}"): answer}


class ImportRun:
    """The made-up run: ``run_dir``, ``state_root``, ``plan_run``, the ``plan`` projection and the ``team`` file."""

    def __init__(self, run_dir, state_root, plan_run, plan, team):
        self.run_dir = run_dir
        self.state_root = state_root
        self.plan_run = plan_run
        self.plan = plan
        self.team = team

    @property
    def iteration_dir(self):
        return self.state_root / OWN_KEY

    @property
    def index(self):
        return self.state_root / "iterations.jsonl"

    def write_team(self, imports):
        """Change the run's ``config.lock.json`` to a team file with these imports."""
        self.team = team_file(self.state_root, imports)
        (self.run_dir / "config.lock.json").write_text(
            json.dumps(self.team, indent=2), encoding="utf-8"
        )


def make_import_run(base, plan, plan_run, imports=()):
    """The run folder ``intake`` would leave before the import (S0 steps 1 to 9), for the Iteration 4 shaped plan."""
    base = Path(base)
    state_root = base / "state"
    state_root.mkdir(exist_ok=True)
    it = planrun.ITERATION
    own = {**it, "handoff": None, "run": RUN_ID}
    key = state.iteration_key(state_root, own, TEAM)
    assert key == OWN_KEY
    run_dir = state.new_run(
        state_root, key, RUN_ID, form="plan-run", plan_hash=plan["plan_hash"]
    )
    flags = {
        "plan_run": str(plan_run),
        "iteration": it["id"],
        "previous": None,
        "config": None,
    }
    facts = {
        "v": 1,
        "run": RUN_ID,
        "flags": flags,
        "state_root": str(state_root),
        "iteration": {**it, "key": key, "time_zone": "UTC", "due_ms": None},
    }
    (run_dir / "facts.json").write_text(json.dumps(facts, indent=2), encoding="utf-8")
    (run_dir / "inputs" / "plan-projection.json").write_text(
        json.dumps(plan, indent=2), encoding="utf-8"
    )
    made = ImportRun(run_dir, state_root, plan_run, plan, {})
    made.write_team(imports)
    return made
