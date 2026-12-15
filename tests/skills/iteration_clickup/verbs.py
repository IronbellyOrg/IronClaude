"""Run one verb of ``scripts/iterclick.py`` through ``main`` with everything injected.

Not a test module. ``VerbRunner`` passes the fake ClickUp transport, a fake ``gh`` runner, a
fixed ``now``, a ``sleep`` that records instead of waiting, a temporary ``HOME`` and a
temporary ``project_root`` (so no lookup reads a real folder), captures what the verb
printed, and asserts after every call that the fake ClickUp recorded no ``POST``, ``PUT`` or
``DELETE``. Every test of a verb that is built in the C-1 increment runs through it.

``make_plan_run`` and ``make_run`` build a made-up planning folder and a made-up run folder
(through ``lib/state.py``) for a test that starts at a later verb.
"""

import json
from pathlib import Path

import yaml

from .fake_clickup import FakeClickUp
from .loader import load_iterclick, load_lib

iterclick = load_iterclick()
state = load_lib("state")

NOW = 1_797_000_000.0  # a made-up time.time() value
ITERATION_KEY = "demo-iteration"
RUN_ID = f"icu-{ITERATION_KEY}-20261214-0930"
ITERATION_ID = "it-demo-1"


class Done:
    """What one call printed: the exit code, stdout, stderr, the ITERCLICK lines and the block."""

    def __init__(self, code, out, err):
        self.code = code
        self.out = out
        self.err = err
        self.lines = [ln for ln in out.splitlines() if ln.startswith("ITERCLICK ")]

    @property
    def line(self):
        assert len(self.lines) == 1, self.out
        return self.lines[0]

    @property
    def block_text(self):
        """Everything printed after the ITERCLICK line (the result block, or nothing)."""
        return self.out.split(self.line + "\n", 1)[1]

    @property
    def block(self):
        text = self.block_text
        return yaml.safe_load(text)["iteration_clickup_return"] if text else None


class VerbRunner:
    def __init__(self, tmp_path, capsys, fake=None, gh=None):
        self.tmp_path = Path(tmp_path)
        self.capsys = capsys
        self.home = self.tmp_path / "home"
        self.project_root = self.tmp_path / "project"
        self.home.mkdir()
        self.project_root.mkdir()
        self.fake = fake if fake is not None else FakeClickUp()
        self.gh = gh if gh is not None else _no_gh
        self.sleeps = []

    def run(self, *argv, fake=None):
        transport = fake if fake is not None else self.fake
        code = iterclick.main(
            list(argv),
            transport=transport,
            runner=self.gh,
            now=lambda: NOW,
            sleep=self.sleeps.append,
            clock=lambda: 0.0,
            home=self.home,
            project_root=self.project_root,
        )
        captured = self.capsys.readouterr()
        assert transport.writes() == [], "a verb of this increment made a ClickUp write"
        return Done(code, captured.out, captured.err)


def _no_gh(argv, **kwargs):
    raise AssertionError(f"a test that names no GitHub read made one: {argv}")


def make_plan_run(base):
    """A made-up planning run folder (a folder only: this increment's framework reads nothing in it)."""
    plan = Path(base) / "plan-run"
    plan.mkdir()
    return plan


def make_run(base, form="plan-run", plan_run=None, with_facts=True):
    """A made-up run folder of the demo iteration; its ``facts.json`` holds the start flags."""
    state_root = Path(base) / "state"
    state_root.mkdir(exist_ok=True)
    run_dir = state.new_run(
        state_root, ITERATION_KEY, RUN_ID, form=form, plan_hash="a" * 64
    )
    if with_facts:
        flags = {
            "plan_run": None if plan_run is None else str(plan_run),
            "iteration": ITERATION_ID,
            "previous": None,
            "config": None,
        }
        (run_dir / "facts.json").write_text(
            json.dumps({"v": 1, "run": RUN_ID, "flags": flags}), encoding="utf-8"
        )
    return run_dir


def listing(root):
    """Every path under ``root`` with its size, to show that nothing was written."""
    return sorted(
        (p.relative_to(root).as_posix(), p.stat().st_size if p.is_file() else -1)
        for p in Path(root).rglob("*")
    )
