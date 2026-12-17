"""A run that went through S0 to S4, ready for ``finish``. Not a test module.

``build`` runs the real ``import``, ``read``, ``derive`` and ``preview`` verbs on the fake ClickUp for the small plan of
``preview_kit.SPEC`` (two feature items and three task items), plays the text worker, and leaves the run folder the way a
``--plan-run`` start leaves it before ``finish`` (no ``run.lock``). The planning skill's ``worker`` verb is a fake driver
script installed under the runner's temporary home: it records its argv and answers ``ok``. One runner serves both the
GitHub reads (made-up issues) and the driver. Every id, name and url is made up.
"""

import contextlib
import io
import json
import os
import runpy
import subprocess
import sys

from .fake_clickup import Response
from .loader import load_lib
from .preview_kit import (
    ALPHA,
    BETA,
    CERI,
    LISTING,
    RHEA,
    WREN,
    Gh,
    ctask,
    made,
    make,
)

state = load_lib("state")
api = load_lib("clickup_api")

DRIVER_PATH = "fake-plan/scripts/driver.py"
# The planning skill's worker verb, as a fake: it records what it was called with and answers ok.
DRIVER = f"""
# the request form of the worker verb: --step --caller-run --caller-base --caller-config --cleanup
import json, os, sys
argv = sys.argv[1:]
mode = "cleanup" if "--cleanup" in argv else "end" if "--end-check" in argv else "prepare"
with open(os.environ["FAKE_DRIVER_LOG"], "a", encoding="utf-8") as fh:
    fh.write(json.dumps({{
        "mode": mode,
        "argv": argv,
        "token_in_env": {api.TOKEN_VARIABLE!r} in os.environ,
    }}) + "\\n")
print(os.environ.get("FAKE_DRIVER_" + mode.upper(), "ok"))
"""
ALL_KEYS = (ALPHA, BETA, CERI, RHEA, WREN)
PEOPLE = {tuple(CERI): "ceri", tuple(RHEA): "rhea", tuple(WREN): "wren"}


class Runner:
    """Stands in for ``subprocess.run``: a ``uv run`` command runs the fake driver in this process, anything else is a
    GitHub read answered by ``preview_kit.Gh``."""

    def __init__(self):
        self.gh = Gh()
        self.calls = []

    def __call__(self, argv, **kwargs):
        if argv[:1] != ["uv"]:
            return self.gh(argv, **kwargs)
        self.calls.append((list(argv), kwargs))
        assert argv[:4] == ["uv", "run", "--no-project", "python"], argv
        saved_env, saved_argv = os.environ, sys.argv
        out, code = io.StringIO(), 0
        try:
            os.environ = dict(kwargs["env"])
            sys.argv = [argv[4], *argv[5:]]
            with contextlib.redirect_stdout(out):
                try:
                    runpy.run_path(argv[4], run_name="__main__")
                except SystemExit as stop:
                    code = stop.code or 0
        finally:
            os.environ, sys.argv = saved_env, saved_argv
        return subprocess.CompletedProcess(argv, code, out.getvalue(), "")


class World:
    """One run at the end of S4: the kit, the tasks the fake lists and the driver's log."""

    def __init__(self, kit, listed, log, runner):
        self.kit, self.listed, self.log, self.driver = kit, listed, log, runner
        self.runner, self.run_dir = kit.runner, kit.run_dir
        self.fake, self.run = kit.runner.fake, kit.run
        self.plan_run, self.state_root = kit.run.plan_run, kit.run.state_root
        self.contract = self.plan_run / "clickup" / "return-contract.yaml"

    def verb(self, *argv):
        return self.runner.run(*argv, "--run", str(self.run_dir))

    def finish(self):
        return self.verb("finish")

    def driver_calls(self):
        if not self.log.exists():
            return []
        return [json.loads(x) for x in self.log.read_text("utf-8").splitlines()]

    def map_every_item(self):
        """Put every wanted item in the journal as made and read back, and list its task: nothing is left to create."""
        events = []
        for number, key in enumerate(ALL_KEYS, 1):
            item = self.kit.item(key)
            task_id = f"task05{number:02d}"
            parent = None
            if key[0] == "task":
                parent = next(
                    e["clickup_id"]
                    for e in events
                    if e["item_key"] == ["feature", key[1]] and e.get("clickup_id")
                )
            events += made(
                key,
                task_id,
                item["name"],
                item["issues"],
                PEOPLE.get(tuple(key)),
                parent,
            )
            self.listed.append(ctask(task_id, name=item["name"], parent=parent))
        self.kit.own_journal(events)

    def settle(self):
        """``read``, ``derive``, the text worker's text and ``preview`` again; the invocation's lock is gone at the end."""
        kit = self.kit
        assert self.verb("read").code == 0
        assert kit.derive().code == 0
        kit.fill()
        state.record(
            kit.run_dir, "texts", ["desired.json"], ["texts.md"], "ok", ended=True
        )
        done = kit.preview()
        assert done.code == 0, done.out
        lock = self.run_dir / "run.lock"
        if lock.exists():
            lock.unlink()
        self.contract.parent.mkdir(exist_ok=True)


def build(tmp_path, capsys, monkeypatch, map_all=False, team=None):
    """The run folder after ``import``, ``read``, ``derive``, the text worker and ``preview`` (``map_all``: every item is
    already made and listed, so nothing is left to create)."""
    log = tmp_path / "driver.log"
    monkeypatch.setenv("FAKE_DRIVER_LOG", str(log))
    listed = []
    routes = {
        LISTING: lambda request: {"tasks": list(listed), "last_page": True},
        ("GET", "/task/{task_id}"): Response({"err": "Task not found"}, 404),
    }
    runner = Runner()
    kit = make(tmp_path, capsys, routes=routes, gh=runner, snapshot=False)
    kit.team(planning_scripts=DRIVER_PATH, **(team or {}))
    driver = kit.runner.home / ".claude" / "skills" / "fake-plan" / "scripts"
    driver.mkdir(parents=True)
    (driver / "driver.py").write_text(DRIVER, encoding="utf-8")
    world = World(kit, listed, log, runner)
    assert world.verb("import").code == 0
    if map_all:
        assert world.verb("read").code == 0
        assert kit.derive().code == 0
        world.map_every_item()
    world.settle()
    return world
