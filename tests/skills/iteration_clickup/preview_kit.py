"""A run folder at the end of step S3, for the tests of ``preview`` and of the verbs after it. Not a test module.

``make`` builds a made-up planning run (the small plan of ``SPEC``: two feature items and three task items), the run
folder ``intake`` would leave, a read snapshot (``live/*-1.json``, in the layout the ``read`` verb writes) and a runner on a
fake ClickUp. ``Kit.derive`` runs the ``derive`` verb, ``Kit.fill`` writes a filled ``texts.md`` the way a text worker
would (its first line ``Status: complete``), ``Kit.preview`` runs ``preview``. ``mapped`` puts a mapped item in the run's
iteration journal (a skill-made item made by a push, or an imported one). Every id, name and url is made up.
"""

import json
from types import SimpleNamespace

from . import planrun
from .fake_clickup import FakeClickUp
from .journal_kit import RUN, ev, intent, write_journal
from .loader import load_lib
from .runs import EARLIER_KEY, OWN_KEY, TEAM, WEB, make_import_run
from .verbs import VerbRunner, iterclick

inputs = load_lib("inputs")
journal = load_lib("journal")
state = load_lib("state")
texts = load_lib("texts")

TOKEN = "sentinel-made-up-token"
DESC = "SENTINEL-DESCRIPTION-TEXT of a made-up task"
WORKSPACE, TARGET = "9000101", "9000103"
DUE = 1_797_760_800_000
LISTING = ("GET", "/team/{workspace_id}/task")
SPEC = {
    "people": [
        {"id": "ceri", "name": "Ceri", "role": "approver"},
        {"id": "rhea", "name": "Rhea", "role": "member"},
        {"id": "wren", "name": "Wren", "role": "member"},
    ],
    "features": [
        {"id": "alpha", "name": "Alpha work"},
        {"id": "beta", "name": "Beta work"},
    ],
    "tasks": [
        {
            "id": "alpha-ceri",
            "feature": "alpha",
            "person": "ceri",
            "stories": ["[BUG]: first story", "second story"],
        },
        {
            "id": "alpha-rhea",
            "feature": "alpha",
            "person": "rhea",
            "stories": ["third story"],
        },
        {
            "id": "beta-wren",
            "feature": "beta",
            "person": "wren",
            "stories": ["[Feature] fourth story"],
        },
    ],
}
ALPHA, BETA = ["feature", "alpha"], ["feature", "beta"]
CERI = ["task", "alpha", "ceri"]
RHEA = ["task", "alpha", "rhea"]
WREN = ["task", "beta", "wren"]
FEATURE_TEXT = (
    "This feature groups one part of the planned work. "
    "It matters because the team needs one place to see it."
)
TASK_TEXT = "This work covers the stories listed below. It keeps the plan for the iteration moving."
TASK_ACCEPT = "- Every listed story is finished or has a note saying what is left"


def github_ok(repo=WEB, state_word="open", reason=None):
    return {
        "read": "ok",
        "state": state_word,
        "state_reason": reason,
        "repository": repo,
        "assignees": [],
    }


def ctask(task_id, name=None, parent=None, text=None, **extra):
    """One task as ClickUp lists it; its description holds DESC and ``text``."""
    out = {
        "id": task_id,
        "name": name or f"Name of {task_id}",
        "parent": parent,
        "url": f"https://app.clickup.com/t/{task_id}",
        "list": {"id": TARGET},
        "status": {"status": "to do", "type": "open"},
        "date_closed": None,
        "assignees": [{"id": 9000201}],
        "creator": {"id": 9000203},
        "tags": [],
        "markdown_description": "\n".join(p for p in (DESC, text) if p),
    }
    out.update(extra)
    return out


class Gh:
    """The fake runner of the GitHub reader: every issue is open and in the plan's repository."""

    def __init__(self):
        self.calls = []

    def __call__(self, argv, **kwargs):
        self.calls.append(list(argv))
        body = {
            "state": "open",
            "state_reason": None,
            "repository_url": f"https://api.github.com/repos/{WEB}",
            "assignees": [],
        }
        return SimpleNamespace(returncode=0, stdout=json.dumps(body))


def edit(path, change):
    data = json.loads(path.read_text(encoding="utf-8"))
    change(data)
    path.write_text(json.dumps(data), encoding="utf-8")


def plain(word, key, action, **extra):
    """An event like ``journal_kit.ev`` builds, without the id scan: a real SHA-256 of a made-up text is no real id."""
    return {"ev": word, "run": RUN, "action": action, "item_key": key, **extra}


def imported(key, task_id, **extra):
    fields = {"name": "An imported name", "kind": key[0]}
    fields.update(extra)
    return plain(
        "imported",
        key,
        "import:aaaaaaaaaaaa",
        clickup_id=task_id,
        url=f"https://app.clickup.com/t/{task_id}",
        **fields,
    )


def made(key, task_id, name, issues=(), person=None, parent=None, desc=DESC):
    """The events of a push that made an item and read it back: ``intent``, ``created`` and ``verified``."""
    action = f"1:p-{task_id[-2:]}"
    return [
        intent(
            key,
            action,
            OWN_KEY,
            name=name,
            list=TARGET,
            kind=key[0],
            person_id=person,
            issues=list(issues),
            parent_clickup_id=parent,
        ),
        ev(
            "created",
            key,
            action,
            clickup_id=task_id,
            url=f"https://app.clickup.com/t/{task_id}",
            found_by="response",
        ),
        plain(
            "verified",
            key,
            action,
            live_name_sha256=journal._digest(name),
            live_desc_sha256=journal._digest(desc),
            status="to do",
            assignee_ids=[],
        ),
    ]


class Kit:
    """One made-up run at the end of S2 or S3, its runner and the helpers the cases share."""

    def __init__(self, run, runner, plan, tmp_path):
        self.run = run
        self.run_dir = run.run_dir
        self.runner = runner
        self.plan = plan
        self.tmp_path = tmp_path

    # ---- files
    def path(self, name):
        return self.run_dir / name

    def read(self, name):
        return self.path(name).read_text(encoding="utf-8")

    def load(self, name):
        return json.loads(self.read(name))

    def codes(self):
        return state.read_state(self.run_dir)["codes"]

    # ---- the world
    def live(self, tasks=(), extra=(), github=None, number=1):
        """Write ``live/github-<n>.json`` then ``live/clickup-<n>.json`` (the layout of the ``read`` verb)."""
        live = self.path("live")
        live.mkdir(exist_ok=True)
        head = {"v": 1, "generation": number, "read_at": "at-a-time"}
        stories = {s["ref"]: github_ok() for s in self.plan["stories"]}
        stories.update(github or {})
        (live / f"github-{number}.json").write_text(
            json.dumps({**head, "stories": stories}), encoding="utf-8"
        )
        rows = [self.row(t) for t in tasks] + list(extra)
        (live / f"clickup-{number}.json").write_text(
            json.dumps(
                {
                    **head,
                    "workspace_id": WORKSPACE,
                    "scope": [TARGET],
                    "max_pages": 20,
                    "listed": len(rows),
                    "tasks": rows,
                }
            ),
            encoding="utf-8",
        )

    def row(self, task, how="listed"):
        return iterclick._task_row(task, str(task["id"]), how)

    def own_journal(self, events):
        write_journal(self.run.iteration_dir, events)
        journal.rebuild(self.run.iteration_dir)

    def earlier_journal(self, events, key=EARLIER_KEY):
        folder = self.run.state_root / key
        write_journal(folder, events)
        journal.rebuild(folder)

    def team(self, **change):
        self.run.team.update(change)
        self.path("config.lock.json").write_text(
            json.dumps(self.run.team), encoding="utf-8"
        )

    # ---- the verbs
    def derive(self):
        return self.runner.run("derive", "--run", str(self.run_dir))

    def preview(self):
        return self.runner.run("preview", "--run", str(self.run_dir))

    def desired(self):
        return self.load("desired.json")

    def fill(self, overrides=None, first="Status: complete"):
        """Play the text worker: fill every marker of the stub of ``desired.json`` and set the first line."""
        desired = self.desired()
        stub = texts.make_stub(desired)
        head, *parts = stub.split("\n## ")
        filled = []
        for part in parts:
            header = part.split("\n", 1)[0]
            item = next(i for i in desired["items"] if json.dumps(i["key"]) == header)
            pair = (overrides or {}).get(header) or (
                (FEATURE_TEXT, "none")
                if item["kind"] == "feature"
                else (TASK_TEXT, TASK_ACCEPT)
            )
            part = part.replace(texts.MARK_WHAT_WHY, pair[0], 1)
            filled.append(part.replace(texts.MARK_ACCEPTANCE, pair[1], 1))
        text = "\n## ".join([head, *filled])
        (self.run_dir / "texts.md").write_text(
            first + text[len("Status: incomplete") :], encoding="utf-8"
        )

    def to_preview(self):
        """``derive``, ``fill`` and ``preview``; every one must end well. Returns what ``preview`` printed."""
        assert self.derive().code == 0
        self.fill()
        done = self.preview()
        assert done.code == 0, done.out
        return done

    def item(self, key):
        return next(i for i in self.desired()["items"] if i["key"] == key)


def make(
    tmp_path,
    capsys,
    *,
    spec=None,
    plan_run=None,
    tasks=(),
    github=None,
    previous_key=None,
    previous=None,
    writes=None,
    routes=None,
    gh=None,
    snapshot=True,
):
    """The run folder after ``intake`` and ``read`` for the plan of ``spec`` (or the plan run given), and its runner."""
    plan_run = plan_run or planrun.build_planning_run(
        tmp_path / "plan-run", spec or SPEC
    )
    plan = inputs.plan_projection(plan_run, planrun.ITERATION["id"])
    run = make_import_run(tmp_path, plan, plan_run)
    if writes:
        run.team["writes"] = {**run.team["writes"], **writes}
        (run.run_dir / "config.lock.json").write_text(
            json.dumps(run.team), encoding="utf-8"
        )

    def facts(data):
        data["iteration"]["due_ms"] = DUE
        if previous_key:
            data["previous"] = {
                "from": "flag",
                "iteration_id": "iter-three",
                "key": previous_key,
            }

    edit(run.run_dir / "facts.json", facts)
    empty = {"v": 1, "handoff": None, "stories": [], "bare_files": [], "warnings": []}
    (run.run_dir / "inputs" / "previous-projection.json").write_text(
        json.dumps(previous or empty), encoding="utf-8"
    )
    runner = VerbRunner(tmp_path, capsys, fake=FakeClickUp(routes=routes), gh=gh)
    kit = Kit(run, runner, plan, tmp_path)
    if snapshot:
        kit.live(tasks, github=github)
    return kit


__all__ = [
    "ALPHA",
    "BETA",
    "CERI",
    "DESC",
    "DUE",
    "FEATURE_TEXT",
    "Gh",
    "Kit",
    "LISTING",
    "OWN_KEY",
    "RHEA",
    "SPEC",
    "TARGET",
    "TASK_ACCEPT",
    "TASK_TEXT",
    "TEAM",
    "TOKEN",
    "WEB",
    "WORKSPACE",
    "WREN",
    "ctask",
    "edit",
    "github_ok",
    "imported",
    "made",
    "make",
    "plain",
]
