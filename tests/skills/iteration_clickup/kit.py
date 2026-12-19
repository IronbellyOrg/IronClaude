"""The helpers the flow tests share. Not a test module.

``Flow`` is one made-up world: a team file, a planning run, a state folder, a fake ClickUp (``world.World``) and a fake
GitHub reader, with the driver run through ``main`` and its output captured. ``fill_texts`` plays the session that
fills the text file.
"""

import io
import json
import re

from . import planrun, world
from .loader import FIXTURES, load_iterclick

TOKEN = "sentinel-made-up-token"
iterclick = load_iterclick()


class Result:
    def __init__(self, code, text):
        self.code, self.text = code, text

    @property
    def line(self):
        return next(
            (ln for ln in self.text.splitlines() if ln.startswith("ITERCLICK ")), ""
        )

    def field(self, name):
        found = re.search(rf"\b{name}=(\"[^\"]*\"|\S+)", self.line)
        return (
            json.loads(found.group(1))
            if found and found.group(1).startswith('"')
            else (found.group(1) if found else None)
        )


def team_file(state_root, change=None):
    team = json.loads(
        (FIXTURES / "config" / "team-example.json").read_text(encoding="utf-8")
    )
    team["state_root"] = str(state_root)
    if change:
        change(team)
    return team


def fill_texts(run_dir):
    """Play the session: fill every marker of ``texts.md`` the same way for every item."""
    path = run_dir / "texts.md"
    text = path.read_text(encoding="utf-8")
    text = text.replace(
        "WHAT_WHY: {{FILL}}",
        "WHAT_WHY: This work covers the stories listed below. It keeps the plan for the iteration moving.",
    )
    text = text.replace(
        "{{FILL}}", "- Every listed story is finished or has a note saying what is left"
    )
    path.write_text(text, encoding="utf-8")


class Flow:
    def __init__(
        self, tmp_path, monkeypatch, *, plan_run=None, team_change=None, gh=None, w=None
    ):
        monkeypatch.setenv("CLICKUP_API_TOKEN", TOKEN)
        self.state_root = tmp_path / "state"
        self.state_root.mkdir()
        self.plan_run = plan_run or planrun.build_planning_run(tmp_path / "plan-run")
        self.team = team_file(self.state_root, team_change)
        self.team_path = tmp_path / "team.json"
        self.team_path.write_text(json.dumps(self.team), encoding="utf-8")
        self.world = w or world.World()
        self.gh = gh or world.Gh()
        self.run_dir = None
        self.tmp_path = tmp_path

    def main(self, *argv):
        out = io.StringIO()
        self.clock = getattr(self, "clock", 1_800_000_000.0)

        def now():
            self.clock += 1  # a second per look at the clock, so two runs never share a folder name
            return self.clock

        code = iterclick.main(
            list(argv),
            transport=self.world,
            runner=self.gh,
            sleep=lambda s: None,
            now=now,
            out=out,
        )
        return Result(code, out.getvalue())

    def intake(self, previous="none", iteration=None):
        argv = [
            "intake",
            "--plan-run",
            str(self.plan_run),
            "--iteration",
            iteration or planrun.ITERATION["id"],
            "--config",
            str(self.team_path),
        ]
        if previous:
            argv += ["--previous", str(previous)]
        done = self.main(*argv)
        folders = sorted(self.state_root.glob("*/state.json"))
        if folders:
            self.run_dir = folders[-1].parent
        return done

    def verb(self, name, *more):
        return self.main(name, "--run", str(self.run_dir), *more)

    def to_preview(self, previous="none"):
        assert self.intake(previous).code == 0
        for name in ("read", "derive"):
            assert self.verb(name).code == 0, name
        assert self.verb("texts", "--prepare").code == 0
        if (self.run_dir / "texts.md").is_file():
            fill_texts(self.run_dir)
        done = self.verb("texts", "--check")
        assert done.code == 0, done.text
        preview = self.verb("preview")
        assert preview.code == 5, preview.text
        return preview

    def code(self):
        return self.load("preview.json")["code"]

    def line(self, *words, code=None):
        return " ".join(["approved", code or self.code(), *words])

    def apply(self, *words, dry=False, by="ceri", extra=()):
        argv = [
            "apply",
            "--run",
            str(self.run_dir),
            "--approved",
            self.line(*words),
            "--by",
            by,
            *extra,
        ]
        if dry:
            argv.append("--dry-run")
        return self.main(*argv)

    def load(self, name):
        return json.loads((self.run_dir / name).read_text(encoding="utf-8"))
