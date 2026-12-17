"""The offline replay of the C-1 verbs for the Iteration 4 shaped plan. Not a test module.

``Replay`` runs ``intake``, ``read``, ``derive``, ``texts`` (``--prepare``, a deterministic stand-in for the model that
fills the stub, ``--check``) and ``preview`` through ``verbs.VerbRunner`` on a made-up planning run, with the fake ClickUp
(only reads are served, and the runner asserts no write), a fake GitHub reader that answers per issue, and the planning
skill's ``worker`` verb as a fake driver script that answers ``ok``. Nothing here reads a real folder, a real GitHub
issue or a real ClickUp list.

``Profile`` holds the values a preview file fixes (list id, due date, priority, tags, Department ids, assignee ids). It is
read from a preview file (the scrubbed copy in ``fixtures/preview/`` or, in the opt-in case, the real one), turned into the
team file and the planning run that the replay uses, and compared with the replay's own ``preview.json`` by
``compare``. ``compare`` returns one boolean per field family and never a value, so the opt-in case can report only the
family that differs.
"""

import contextlib
import io
import json
import os
import runpy
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from types import SimpleNamespace

from . import planrun
from .fake_clickup import FakeClickUp
from .journal_kit import install_clock
from .loader import FIXTURES, load_lib
from .runs import HANDOFF, THREE, WEB, entry_three, task_route, team_file
from .verbs import VerbRunner

api = load_lib("clickup_api")
inputs = load_lib("inputs")
state = load_lib("state")
texts = load_lib("texts")

PREVIEW_DIR = FIXTURES / "preview"
SCRUBBED_JSON = PREVIEW_DIR / "iteration4-preview-scrubbed.json"
SCRUBBED_MD = PREVIEW_DIR / "iteration4-preview-scrubbed.md"
TOKEN = "sentinel-made-up-token"
AGENT_DEFAULT = "iterplan-worker"
DRIVER_PATH = "fake-plan/scripts/driver.py"
LISTING = ("GET", "/team/{workspace_id}/task")
PRIORITY_WORDS = {"urgent": 1, "high": 2, "normal": 3, "low": 4}
DUE_SHAPE = "%Y-%m-%d %H:%M UTC"

# The planning skill's worker verb, as a fake: it records its argv and answers ok (a line the framework reads).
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
print("ok")
"""


class Gh:
    """The fake runner of the GitHub reader: every issue is open and in the repository its path names, except the ones
    ``closed`` lists (a dict from ``owner/name#N`` to the state reason GitHub gives)."""

    def __init__(self, closed=None):
        self.closed = dict(closed or {})
        self.calls = []

    def __call__(self, argv, **kwargs):
        path = argv[2]
        self.calls.append(path)
        repo, number = path[len("repos/") :].split("/issues/")
        reason = self.closed.get(f"{repo}#{number}")
        body = {
            "state": "closed" if reason else "open",
            "state_reason": reason,
            "repository_url": f"https://api.github.com/repos/{repo}",
            "assignees": [],
        }
        return SimpleNamespace(returncode=0, stdout=json.dumps(body))


class Runner:
    """Stands in for ``subprocess.run``: a ``uv run`` command runs the fake driver in this process; anything else is a
    GitHub read answered by ``gh``."""

    def __init__(self, gh):
        self.gh = gh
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


# ------------------------------------------------------------------------------------------ the profile
class Profile:
    """What a preview file fixes, and what the replay's team file and planning run take from it."""

    def __init__(self, preview):
        target, defaults = preview["target"], preview["defaults"]
        self.preview = preview
        self.workspace_id = target["workspace_id"]
        self.folder_id = target["folder_id"]
        self.list_id = target["list_id"]
        self.department = dict(defaults["department"])
        self.status = defaults["status"]
        first = preview["stories"][0]
        self.priority_word = first["priority"]
        self.due = first["due"]
        when = datetime.strptime(self.due, DUE_SHAPE).replace(tzinfo=timezone.utc)
        self.due_date = when.strftime("%Y-%m-%d")
        self.due_time = when.strftime("%H:%M")
        self.due_ms = int(when.timestamp() * 1000)
        story_tags, task_tags = first["tags"], first["subtasks"][0]["tags"]
        self.tags = {
            "common": [t for t in story_tags if t in task_tags],
            "feature": next(t for t in story_tags if t not in task_tags),
            "task": next(t for t in task_tags if t not in story_tags),
        }
        self.items = [
            item for story in preview["stories"] for item in (story, *story["subtasks"])
        ]

    def person_ids(self, plan):
        """Map each planning person id to the assignee id the preview gives that person's tasks (the plan's features in
        order, each with its tasks in order, and the preview's stories with their subtasks are the same sequence);
        None when two tasks of one person disagree."""
        found = {}
        flat = [t for story in self.preview["stories"] for t in story["subtasks"]]
        tasks = [
            t
            for feature in plan["features"]
            for t in plan["tasks"]
            if t["feature"] == feature["id"]
        ]
        for task, subtask in zip(tasks, flat, strict=True):
            uid = subtask["assignee_ids"][0]
            if found.setdefault(task["person"], uid) != uid:
                return None
        return found

    def team_change(self, plan):
        """A function that makes a team file out of the standard one: this list, Department, priority, tags, due time
        and these people."""
        ids = self.person_ids(plan)

        def change(team):
            team["workspace_id"] = str(self.workspace_id)
            team["folder_id"] = str(self.folder_id)
            team["list_id"] = str(self.list_id)
            team["department"] = self.department
            team["priority"] = PRIORITY_WORDS[self.priority_word]
            team["status_open"] = self.status
            team["tags"] = self.tags
            team["due_local_time"] = self.due_time
            for pid, uid in ids.items():
                team["people"][pid]["clickup_user_id"] = uid

        return change


def load_scrubbed():
    return json.loads(SCRUBBED_JSON.read_text(encoding="utf-8"))


def shaped_plan(dest, end=None):
    """The Iteration 4 shaped planning run; ``end`` (yyyy-mm-dd) changes the iteration's end date and its start (eleven
    days before), and the plan is approved again."""
    run = planrun.build_iteration4_shaped(dest)
    if end:
        start = (date.fromisoformat(end) - timedelta(days=11)).isoformat()
        planrun.edit_json(
            run, "facts.json", lambda d: d["iteration"].update(start=start, end=end)
        )
    return run


def renumber(plan_run, numbers):
    """Give plan stories other issue numbers: ``numbers`` maps the number a story has to the one it gets (the plan is
    approved again, because ``keys.tsv`` is part of the plan hash)."""
    path = plan_run / "keys.tsv"
    head, *rows = path.read_text(encoding="utf-8").splitlines()
    column = head.split("\t").index("number")
    out = [head]
    for row in rows:
        cells = row.split("\t")
        cells[column] = str(numbers.get(int(cells[column]), int(cells[column])))
        out.append("\t".join(cells))
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    planrun.write_approval(plan_run)


def compare(profile, replay_preview, desired):
    """One boolean per field family, the replay's 17 items against the preview file's. No value is returned.

    ``replay_preview`` is the replay's ``preview.json`` and ``desired`` its ``desired.json``.
    """
    rows, items = replay_preview["rows"], desired["items"]
    wanted = profile.items
    out = {"count": len(rows) == len(items) == len(wanted) == 17}
    if not out["count"]:
        return out
    pairs = list(zip(rows, items, wanted, strict=True))
    out["kind"] = all(
        r["kind"] == {"story": "feature", "subtask": "task"}[w["item_type"]]
        for r, _, w in pairs
    )
    out["list_id"] = str(replay_preview["list_id"]) == str(profile.list_id)
    out["due"] = all(
        str(r["body"]["due_date"]) == str(profile.due_ms) and w["due"] == profile.due
        for r, _, w in pairs
    )
    out["priority"] = all(
        r["body"]["priority"] == PRIORITY_WORDS[w["priority"]] for r, _, w in pairs
    )
    out["tags"] = all(list(r["body"]["tags"]) == list(w["tags"]) for r, _, w in pairs)
    dep = profile.department
    out["department"] = all(
        r["body"]["custom_fields"]
        == [{"id": dep["field_id"], "value": dep["option_id"]}]
        and d["fields"]["department"]["name"] == w["custom_fields"]["department"]
        for r, d, w in pairs
    )
    out["assignees"] = all(
        [str(x) for x in r["body"]["assignees"]] == [str(x) for x in w["assignee_ids"]]
        for r, _, w in pairs
    )
    out["status"] = all(r["body"]["status"] == profile.status for r, _, _ in pairs)
    out["issue_counts"] = all(
        len(r["issues"]) == len(w["github_issues"])
        for r, _, w in pairs
        if r["kind"] == "task"
    )
    return out


# ------------------------------------------------------------------------------------------- the replay
def good_routes(team, listed=None):
    writer = team["people"][team["writer"]]["clickup_user_id"]
    members = [{"user": {"id": p["clickup_user_id"]}} for p in team["people"].values()]
    return {
        ("GET", "/user"): {"user": {"id": writer}},
        ("GET", "/list/{list_id}"): {
            "id": team["list_id"],
            "name": "Example list",
            "folder": {"id": team["folder_id"]},
            "statuses": [
                {"status": w, "type": "custom"}
                for w in (team["status_open"], team["status_closed"])
            ],
        },
        ("GET", "/team"): {"teams": [{"id": team["workspace_id"], "members": members}]},
        LISTING: lambda request: {"tasks": list(listed or []), "last_page": True},
    }


def filler(item):
    """The deterministic text the stand-in worker writes for one item: what and why, then the acceptance line."""
    if item["kind"] == "feature":
        return (
            f"This feature groups the planned work on {item['feature']}. "
            "It matters because the team needs one place to see how that work is going.",
            "none",
        )
    return (
        f"This work covers the stories listed below for {item['feature']}. "
        "It keeps the plan for the iteration moving.",
        "- Every listed story is finished or has a note saying what is left",
    )


class Replay:
    """One run folder walked from ``intake`` to ``preview`` on the made-up world of this module."""

    def __init__(
        self,
        tmp_path,
        capsys,
        monkeypatch,
        *,
        plan_run=None,
        team=None,
        imports=(),
        receipts=(),
        gh=None,
        listed=(),
        previous=None,
        iteration_id=None,
    ):
        self.tmp_path = tmp_path
        install_clock(monkeypatch)
        monkeypatch.setenv(api.TOKEN_VARIABLE, TOKEN)
        monkeypatch.setenv("FAKE_DRIVER_LOG", str(tmp_path / "driver.log"))
        self.state_root = tmp_path / "state"
        self.state_root.mkdir()
        self.plan_run = plan_run or planrun.build_iteration4_shaped(
            tmp_path / "plan-run"
        )
        self.iteration_id = iteration_id or planrun.ITERATION["id"]
        self.team = team_file(self.state_root, imports)
        self.team["due_local_time"] = "10:00"
        self.team["planning_scripts"] = DRIVER_PATH
        if team:
            team(self.team)
        self.team_path = tmp_path / "team.json"
        self.team_path.write_text(json.dumps(self.team, indent=2), encoding="utf-8")
        found = [inputs.read_receipt(p, WEB) for p in receipts]
        self.fake = FakeClickUp(
            routes={**good_routes(self.team, listed), **task_route(found)}
        )
        self.gh = gh or Gh()
        self.runner = VerbRunner(tmp_path, capsys, fake=self.fake, gh=Runner(self.gh))
        self.previous = previous
        self.install_agent_and_driver()
        self.run_dir = None

    @classmethod
    def for_profile(cls, profile, tmp_path, capsys, monkeypatch, **more):
        """A replay whose planning run, team file and fake ClickUp take their values from a preview file's profile."""
        plan_run = shaped_plan(tmp_path / "plan-run", end=profile.due_date)
        plan = inputs.plan_projection(plan_run, planrun.ITERATION["id"])
        return cls(
            tmp_path,
            capsys,
            monkeypatch,
            plan_run=plan_run,
            team=profile.team_change(plan),
            **more,
        )

    # ---- the world
    def install_agent_and_driver(self):
        agent = self.runner.project_root / ".claude" / "agents"
        agent.mkdir(parents=True)
        (agent / f"{self.team['text_worker']}.md").write_text("made up\n", "utf-8")
        driver = self.runner.home / ".claude" / "skills" / "fake-plan" / "scripts"
        driver.mkdir(parents=True)
        (driver / "driver.py").write_text(DRIVER, encoding="utf-8")

    def verb(self, *argv):
        return self.runner.run(*argv, "--run", str(self.run_dir))

    # ---- the steps
    def intake(self):
        argv = [
            "intake",
            "--plan-run",
            str(self.plan_run),
            "--iteration",
            self.iteration_id,
            "--config",
            str(self.team_path),
        ]
        if self.previous:
            argv += ["--previous", str(self.previous)]
        done = self.runner.run(*argv)
        folders = sorted(self.state_root.glob("*/runs/*"))
        assert len(folders) == 1, "intake made no run folder, or more than one"
        self.run_dir = folders[0]
        return done

    def fill_stub(self):
        """Play the text worker: fill every marker of ``texts.md`` and write the guard log it would leave."""
        desired = self.desired()
        head, *parts = (self.run_dir / "texts.md").read_text("utf-8").split("\n## ")
        by_key = {json.dumps(i["key"]): i for i in desired["items"]}
        filled = []
        for part in parts:
            item = by_key[part.split("\n", 1)[0]]
            what_why, acceptance = filler(item)
            part = part.replace(texts.MARK_WHAT_WHY, what_why, 1)
            filled.append(part.replace(texts.MARK_ACCEPTANCE, acceptance, 1))
        (self.run_dir / "texts.md").write_text("\n## ".join([head, *filled]), "utf-8")
        guard = self.run_dir / "guard"
        guard.mkdir(exist_ok=True)
        (guard / "clickup-text-1.log").write_text("allowed Edit of texts.md\n", "utf-8")

    def go(self):
        """Run every verb up to ``preview``; each must end well. Returns the ``preview`` result."""
        assert self.intake().code == 0, "intake did not end well"
        assert self.verb("read").code == 0, "read did not end well"
        assert self.verb("derive").code == 0, "derive did not end well"
        assert self.verb("texts", "--prepare").code == 0, "texts --prepare failed"
        self.fill_stub()
        done = self.verb("texts", "--check")
        assert done.code == 0 and "result=pass" in done.line, "texts --check failed"
        done = self.verb("preview")
        assert done.code == 0, "preview did not end well"
        return done

    def finish(self):
        return self.verb("finish")

    # ---- the files
    def load(self, name):
        return json.loads((self.run_dir / name).read_text(encoding="utf-8"))

    def desired(self):
        return self.load("desired.json")

    def preview_json(self):
        return self.load("preview.json")

    def requests(self):
        return [(r["method"], r["path"]) for r in self.fake.requests]


__all__ = [
    "HANDOFF",
    "SCRUBBED_MD",
    "THREE",
    "Gh",
    "Profile",
    "Replay",
    "Runner",
    "compare",
    "entry_three",
    "load_scrubbed",
    "renumber",
    "shaped_plan",
]
