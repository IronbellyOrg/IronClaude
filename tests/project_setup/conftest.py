"""A fake GitHub behind the ``Runner``: no test here starts ``gh``, ``git`` or ``orca``."""

from __future__ import annotations

import base64
import json
from pathlib import Path

import pytest

from superclaude.cli.issue_watch.runner import CommandResult
from superclaude.cli.project_setup import check
from superclaude.cli.project_setup.requirements import (
    COMPLEXITY_OPTIONS,
    ISSUE_STATUS_OPTIONS,
    PIPELINE_OPTIONS,
    PRIORITY_OPTIONS,
    STATUS_OPTIONS,
)

REPO = "IronbellyOrg/demo"
ROLES = "[roles]\n\tdevelopment = main\n"


def select(fid, name, options):
    return {
        "id": fid,
        "name": name,
        "dataType": "SINGLE_SELECT",
        "options": [
            {"id": f"{fid}_{i}", "name": o, "color": "GRAY", "description": ""}
            for i, o in enumerate(options)
        ],
    }


class World:
    """One repository, its organization and its Projects."""

    def __init__(self, complete: bool = True) -> None:
        self.origin = f"git@github.com:{REPO}.git"
        self.coordinator_origin = self.origin
        self.private = False
        self.plan = "team"
        self.branch = "main"
        self.calls: list[list[str]] = []
        self.writes: list[str] = []
        self.fail: dict[str, str] = {}  # substring of the argv -> stderr
        self.fail_write = ""  # write kind that fails without taking effect
        self.org_fields = [
            {
                "name": n,
                "data_type": "single_select",
                "options": [{"name": o} for o in opts],
            }
            for n, opts in (
                ("Approved", ("Yes",)),
                ("Complexity", COMPLEXITY_OPTIONS),
                ("Priority", PRIORITY_OPTIONS),
            )
        ]
        self.types = ["Bug", "Feature", "Test"]
        self.labels = ["issue-watch:trigger", "bug", "enhancement"]
        self.people = [{"role_name": "admin"}]
        self.files = {".github/branch-roles.conf": ROLES}
        self.projects: dict[str, dict] = {}
        self.linked: list[str] = []
        self.watcher_line = "demo: would_run"
        self.scopes = "'project', 'read:org', 'repo'"
        self.permission = "ADMIN"
        self.orca_path = None  # the checkout Orca lists, when it is not the one in use
        self.checkout = "/work/demo"
        if complete:
            self.add_project("PVT_1", 1, linked=True, complete=True)
        else:
            self.org_fields, self.types, self.labels = [], [], []

    def add_project(self, pid, number, *, linked=False, complete=False, owner="IronbellyOrg",
                    title="demo", items=0, closed=False, status=("Todo", "In Progress", "Done")):  # fmt: skip
        fields = [select(f"{pid}_S", "Status", STATUS_OPTIONS if complete else status)]
        workflows = []
        if complete:
            fields += [
                select(f"{pid}_P", "Pipeline", PIPELINE_OPTIONS),
                select(f"{pid}_R", "Priority", PRIORITY_OPTIONS),
            ]
            workflows = [{"name": "Auto-add to project", "enabled": True}]
        self.projects[pid] = {
            "id": pid, "number": number, "title": title, "closed": closed, "items": items,
            "owner": {"__typename": "Organization", "login": owner},
            "fields": fields, "workflows": workflows,
        }  # fmt: skip
        if linked:
            self.linked.append(pid)
        return self.projects[pid]

    def field(self, pid, name):
        return next(
            (f for f in self.projects[pid]["fields"] if f["name"] == name), None
        )

    # --- the Runner -----------------------------------------------------------------------

    def run(self, argv, timeout, *, cwd=None):
        self.calls.append(list(argv))
        joined = " ".join(argv)
        for needle, stderr in self.fail.items():
            if needle in joined:
                return self._result(argv, "", 1, stderr)
        out = self._answer(argv)
        if out is None:
            return self._result(argv, "", 1, "HTTP 404: Not Found")
        if isinstance(out, CommandResult):
            return out
        return self._result(argv, out if isinstance(out, str) else json.dumps(out))

    @staticmethod
    def _result(argv, stdout, code=0, stderr=""):
        return CommandResult(tuple(argv), code, stdout, stderr, False, None, 0.0)

    def _answer(self, argv):
        if argv[0] == "git":
            coordinator = argv[2].endswith("/Coordinator")
            return self.coordinator_origin if coordinator else self.origin
        if argv[:2] == ["gh", "auth"]:
            return (
                f"Logged in to github.com account tester\nToken scopes: {self.scopes}"
            )
        if argv[0] == "orca":
            kind = "repos" if argv[1] == "repo" else "worktrees"
            checkout = self.orca_path or self.checkout
            path = checkout if argv[1] == "repo" else "/w/demo/Coordinator"
            return {"ok": True, "result": {kind: [{"path": path}], "truncated": False}}
        if argv[1:] == ["issue-watch", "run-all", "--dry-run"]:
            return self.watcher_line
        if argv[1:3] == ["repo", "view"]:
            return {
                "id": "R_1", "isPrivate": self.private, "viewerPermission": self.permission,
                "owner": {"id": "O_1", "login": "IronbellyOrg"},
                "defaultBranchRef": {"name": self.branch} if self.branch else None,
            }  # fmt: skip
        if argv[1:3] == ["label", "list"]:
            return [{"name": n} for n in self.labels]
        if argv[1:3] == ["label", "create"]:
            self.writes.append(f"label {argv[3]}")
            if self.fail_write == "label":
                return self._result(argv, "", 1, "boom")
            self.labels.append(argv[3])
            return ""
        if argv[:4] == ["gh", "api", "--method", "GET"]:
            return self._get(argv[4])
        if "--input" in argv:
            return self._mutate(argv, json.loads(Path(argv[-1]).read_text("utf-8")))
        if argv[:3] == ["gh", "api", "graphql"]:
            return {"data": self._query(argv)}
        raise AssertionError(f"unexpected command: {argv}")

    def _get(self, path):
        path = path.split("?")[0]
        if path.endswith("issue-fields"):
            return self.org_fields
        if path.endswith("issue-types"):
            return [{"name": n} for n in self.types]
        if path == "orgs/IronbellyOrg":
            return {"plan": {"name": self.plan}}
        if path.endswith("collaborators"):
            return self.people
        repo, _, rel = path.removeprefix("repos/").partition("/contents/")
        if repo.endswith("/.github"):
            return self.files.get("owner-default-forms")
        if rel in self.files:
            return {"content": base64.b64encode(self.files[rel].encode()).decode()}
        names = sorted(
            {
                p[len(rel) + 1 :].split("/")[0]
                for p in self.files
                if p.startswith(rel + "/")
            }
        )
        return [{"name": n} for n in names] if names else None

    def _node(self, p):
        return {k: p[k] for k in ("id", "number", "title", "closed", "owner")}

    def _query(self, argv):
        args = dict(a.split("=", 1) for a in argv[3:] if a not in ("-f", "-F"))
        query = args["query"]
        page = {"hasNextPage": False}
        if "repository(" in query:
            nodes = [self._node(self.projects[i]) for i in self.linked]
            return {"repository": {"projectsV2": {"nodes": nodes, "pageInfo": page}}}
        if "projectsV2(first: 100, query" in query:
            nodes = [self._node(p) for p in self.projects.values()]
            return {"organization": {"projectsV2": {"nodes": nodes, "pageInfo": page}}}
        if "repositoryOwner(" in query:
            found = [
                p for p in self.projects.values() if p["number"] == int(args["number"])
            ]
            p = found[0]
            if "workflows(" in query:
                node = {"workflows": {"nodes": p["workflows"], "pageInfo": page}}
            else:
                node = {
                    "items": {"totalCount": p["items"]},
                    "fields": {"nodes": p["fields"], "pageInfo": page},
                }
            return {"repositoryOwner": {"projectV2": node}}
        if "projectV2(number" in query:
            found = [
                p for p in self.projects.values() if p["number"] == int(args["number"])
            ]
            node = (
                self._node(found[0]) | {"items": {"totalCount": found[0]["items"]}}
                if found
                else None
            )
            return {"organization": {"projectV2": node}}
        raise AssertionError(f"unexpected query: {query}")

    def _mutate(self, argv, body):
        query, v = body["query"], body["variables"]
        kind = query.split()[1].split("(")[0]
        self.writes.append(kind)
        if self.fail_write == kind:
            return self._result(argv, "", 1, "timed out")
        if kind == "CreateProject":
            number = len(self.projects) + 1
            self.add_project(f"PVT_{number}", number, title=v["title"])
            made = {"id": f"PVT_{number}", "number": number}
            return {"data": {"createProjectV2": {"projectV2": made}}}
        elif kind == "CreateField":
            self.projects[v["projectId"]]["fields"].append(
                select(
                    f"{v['projectId']}_{v['name']}",
                    v["name"],
                    [o["name"] for o in v["options"]],
                )
            )
        elif kind == "UpdateOptions":
            field = next(
                f
                for p in self.projects.values()
                for f in p["fields"]
                if f["id"] == v["fieldId"]
            )
            field["options"] = [
                {**o, "id": o.get("id") or f"new_{i}"}
                for i, o in enumerate(v["options"])
            ]
        elif kind == "LinkProject":
            self.linked.append(v["projectId"])
        return {"data": {}}


@pytest.fixture
def paths(tmp_path):
    script = tmp_path / "issue_prepare.py"
    words = (
        *ISSUE_STATUS_OPTIONS,
        *PIPELINE_OPTIONS,
        *COMPLEXITY_OPTIONS,
        *PRIORITY_OPTIONS,
    )
    script.write_text(" ".join(f'"{w}"' for w in words), "utf-8")
    return check.Paths(tmp_path / "config", tmp_path / "state", script)


@pytest.fixture
def inspect_world(paths):
    def run(world, number=None):
        target = check.Target(REPO, Path(world.checkout), number)
        return check.inspect(target, world, paths)

    return run


@pytest.fixture
def cli_world(monkeypatch, paths, tmp_path):
    """Invoke the command group against a world, with a terminal unless told otherwise."""
    from click.testing import CliRunner

    from superclaude.cli.project_setup import cli

    def invoke(world, *args, input=None, tty=True):
        checkout = tmp_path / "demo"
        checkout.mkdir(exist_ok=True)
        (checkout / ".git").mkdir(exist_ok=True)
        world.checkout = str(checkout)
        monkeypatch.setattr(cli, "_runner", lambda: world)
        monkeypatch.setattr(cli, "_paths", lambda: paths)
        monkeypatch.setattr(cli, "_is_terminal", lambda: tty)
        verb, rest = args[0], list(args[1:])
        return CliRunner().invoke(
            cli.project_setup_group,
            [verb, "--repo-dir", str(checkout), *rest],
            input=input,
        )

    return invoke
