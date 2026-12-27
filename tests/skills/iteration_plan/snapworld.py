"""A scripted GitHub for the snapshot verbs, and a run folder built straight from fixtures (no intake)."""

import copy
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

SKILL = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-iteration-plan-protocol"
)
sys.path.insert(0, str(SKILL / "scripts"))
from lib import gh, state  # noqa: E402

REAL_GH = gh.Gh
SAMPLE = json.loads(
    (Path(__file__).parent / "fixtures" / "team-sample.json").read_text()
)
NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
ENDING = {"title": "Iteration 3", "start": "2026-11-30"}


def issue(number, assignees=(), title=None, parent=None):
    return {
        "number": number,
        "node_id": f"I_{number}",
        "title": title or f"Issue {number}",
        "state": "open",
        "labels": [{"name": "bug"}],
        "assignees": [{"login": a} for a in assignees],
        "body": f"body of {number}",
        "created_at": "2026-11-01T00:00:00Z",
        "updated_at": "2026-12-01T00:00:00Z",
        "milestone": None,
        "parent_issue_url": f"https://api.github.com/repos/{parent}"
        if parent
        else None,
    }


BASE = "develop"  # the default branch of the world
HEAD = BASE + "-topic"


def pr(number, title="", body="", head=HEAD, base=BASE, merged=False, state_="open"):
    return {
        "number": number,
        "title": title,
        "body": body,
        "state": "closed" if merged else state_,
        "merged_at": "2026-12-05T10:00:00Z" if merged else None,
        "updated_at": "2026-12-05T10:00:00Z",
        "head": {"ref": head},
        "base": {"ref": base},
    }


def item(number, repo, iteration, extra=()):
    nodes = [
        {
            "__typename": "ProjectV2ItemFieldIterationValue",
            "title": iteration,
            "field": {"name": "Iteration"},
        },
        *extra,
    ]
    return {
        "id": f"PVTI_{repo}_{number}",
        "content": {
            "__typename": "Issue",
            "number": number,
            "repository": {"nameWithOwner": repo},
        },
        "fieldValues": {"nodes": nodes},
    }


def single(field, value):
    return {
        "__typename": "ProjectV2ItemFieldSingleSelectValue",
        "name": value,
        "field": {"name": field},
    }


class World:
    """Answers by what the call is. `issues`, `pulls`, `comments`, `branches` map a repository (or issue) to its payload; `counts`
    gives the live open-issue count per repository name, a list is consumed one answer per call (the last repeats)."""

    def __init__(self):
        self.calls = []
        self.issues = {"sample-org/web": [], "sample-org/docs": []}
        self.pulls = {"sample-org/web": [], "sample-org/docs": []}
        self.comments = {}
        self.branches = {"sample-org/web": [], "sample-org/docs": []}
        self.blocked = {}  # (repo, number) -> list, or None for a refused read
        self.events = {}  # (repo, number) -> issue events, or None for a refused read
        self.permissions = {}  # (repo, login) -> the collaborator permission word; `write` when absent
        self.board = []
        self.board_total = None
        self.counts = {}  # name -> int or [int, ...]

    def project_payload(self):
        """The Project as the live Project read answers it: an Iteration field with three iterations, and the release fields."""
        iterations = [
            {
                "id": "IT3",
                "title": "Iteration 3",
                "startDate": "2026-11-30",
                "duration": 14,
            },
            {
                "id": "IT4",
                "title": "Iteration 4",
                "startDate": "2026-12-14",
                "duration": 14,
            },
            {
                "id": "IT5",
                "title": "Iteration 5",
                "startDate": "2026-12-28",
                "duration": 14,
            },
        ]
        return {
            "id": "PVT_sample",
            "title": "Sample board",
            "fields": {
                "nodes": [
                    {
                        "__typename": "ProjectV2IterationField",
                        "id": "F_iter",
                        "name": "Iteration",
                        "configuration": {
                            "iterations": iterations,
                            "completedIterations": [],
                        },
                    },
                    {
                        "__typename": "ProjectV2SingleSelectField",
                        "id": "F_status",
                        "name": "Status",
                        "options": [
                            {"id": "S_back", "name": "Backlog"},
                            {"id": "S_ready", "name": "Ready"},
                        ],
                    },
                    {
                        "__typename": "ProjectV2SingleSelectField",
                        "id": "F_pipe",
                        "name": "Pipeline",
                        "options": [
                            {"id": "P_none", "name": "None"},
                            {"id": "P_tree", "name": "Worktree"},
                            {"id": "P_full", "name": "Full"},
                            {"id": "P_submit", "name": "Full Submit"},
                        ],
                    },
                ]
            },
        }

    def _count(self, name):
        v = self.counts.get(name)
        if v is None:
            return len(self.issues[f"sample-org/{name}"])
        if isinstance(v, list):
            out = v[0]
            if len(v) > 1:
                v.pop(0)
            return out
        return v

    def run(self, args):
        self.calls.append(list(args))
        text = " ".join(args)
        if "graphql" in args:
            if "issues(states:OPEN)" in text:
                name = re.search(r"name=(\S+)", text).group(1)
                return gh.Result(
                    0,
                    json.dumps(
                        {
                            "data": {
                                "repository": {
                                    "issues": {"totalCount": self._count(name)}
                                }
                            }
                        }
                    ),
                )
            if (
                "projectV2(number:$number){id title" in text
            ):  # the Project, its fields and iterations
                return gh.Result(
                    0,
                    json.dumps(
                        {
                            "data": {
                                "organization": {"projectV2": self.project_payload()}
                            }
                        }
                    ),
                )
            if "node(id:$id)" in text:  # one Project item
                wanted = re.search(r"\bid=(\S+)", text).group(1)
                node = next((i for i in self.board if i["id"] == wanted), None)
                return gh.Result(0, json.dumps({"data": {"node": node}}))
            total = (
                self.board_total if self.board_total is not None else len(self.board)
            )
            return gh.Result(
                0,
                json.dumps(
                    {
                        "data": {
                            "organization": {
                                "projectV2": {
                                    "items": {
                                        "totalCount": total,
                                        "pageInfo": {
                                            "hasNextPage": False,
                                            "endCursor": None,
                                        },
                                        "nodes": self.board,
                                    }
                                }
                            }
                        }
                    }
                ),
            )
        path = next(a for a in args[1:] if not a.startswith("-"))
        paged = "--paginate" in args
        m = re.match(r"repos/([^/]+/[^/?]+)/pulls\?(.*)$", path)
        if m:
            repo, query = (
                m.group(1),
                dict(p.split("=", 1) for p in m.group(2).split("&")),
            )
            rows = [
                copy.deepcopy(p)
                for p in self.pulls[repo]
                if query.get("state") in (p["state"], "all")
            ]
            if query.get("sort") == "updated":
                rows.sort(key=lambda p: p.get("updated_at", ""), reverse=True)
            if paged:
                return gh.Result(0, json.dumps([rows]))
            size, page = int(query.get("per_page", 30)), int(query.get("page", 1))
            return gh.Result(0, json.dumps(rows[size * (page - 1) : size * page]))
        m = re.match(r"repos/([^/]+/[^/?]+)/(issues|branches)\?", path)
        if m and paged:
            repo, kind = m.groups()
            data = {
                "issues": self.issues,
                "branches": self.branches,
            }[kind][repo]
            payload = (
                [{"name": b} for b in data]
                if kind == "branches"
                else copy.deepcopy(data)
            )
            if (
                kind == "issues"
            ):  # the issues endpoint also lists pull requests; they must be dropped
                payload += [
                    {
                        "number": 900,
                        "title": "a pull request listed as an issue",
                        "pull_request": {},
                    }
                ]
            return gh.Result(0, json.dumps([payload]))
        m = re.match(r"repos/([^/]+/[^/?]+)/issues/(\d+)/comments\?", path)
        if m and paged:
            return gh.Result(
                0, json.dumps([self.comments.get((m.group(1), int(m.group(2))), [])])
            )
        m = re.match(
            r"repos/([^/]+/[^/?]+)/issues/(\d+)/dependencies/blocked_by(?:\?per_page=100)?$",
            path,
        )
        if m:
            got = self.blocked.get((m.group(1), int(m.group(2))), [])
            return (
                gh.Result(0, json.dumps([got] if paged else got))
                if got is not None
                else gh.Result(1, "", "gh: Forbidden (HTTP 403)")
            )
        m = re.match(r"repos/([^/]+/[^/?]+)/issues/(\d+)/events\?", path)
        if m and paged:
            got = self.events.get((m.group(1), int(m.group(2))), [])
            return (
                gh.Result(0, json.dumps([got]))
                if got is not None
                else gh.Result(1, "", "gh: Forbidden (HTTP 403)")
            )
        m = re.match(r"repos/([^/]+/[^/?]+)$", path)
        if m:  # the repository itself (the default branch)
            return gh.Result(
                0, json.dumps({"full_name": m.group(1), "default_branch": BASE})
            )
        m = re.match(r"repos/([^/]+/[^/?]+)/(issues|pulls)/(\d+)$", path)
        if m:  # one issue or pull request by number
            found = next(
                (
                    i
                    for i in (self.issues if m.group(2) == "issues" else self.pulls)[
                        m.group(1)
                    ]
                    if i["number"] == int(m.group(3))
                ),
                None,
            )
            return (
                gh.Result(0, json.dumps(found))
                if found
                else gh.Result(1, "", "gh: Not Found (HTTP 404)")
            )
        m = re.match(r"repos/([^/]+/[^/?]+)/collaborators/([^/]+)/permission$", path)
        if m:
            return gh.Result(
                0,
                json.dumps(
                    {
                        "permission": self.permissions.get(
                            (m.group(1), m.group(2)), "write"
                        )
                    }
                ),
            )
        return gh.Result(1, "", f"fake: no answer for {path}")

    def branch_calls(self):
        return [c for c in self.calls if any("/branches" in a for a in c)]


def make_run(
    tmp_path, world, monkeypatch, config_edit=None, identity_pattern=None, now=None
):
    """A run folder with a config copy and facts.json as intake leaves them, and a gh that reads `world`. `now` only names the folder."""
    raw = copy.deepcopy(SAMPLE)
    if config_edit:
        config_edit(raw)
    run = state.create_run(tmp_path / "runs", "Iteration 4", now or NOW)
    if identity_pattern:
        raw["branch_issue_pattern"] = identity_pattern
    run.p("config.lock.json").write_text(json.dumps(raw))
    team = tmp_path / "team.json"
    team.write_text(json.dumps(raw))
    facts = {
        "repositories": {
            "WEB": {"node_id": "R_web", "default_branch": BASE},
            "DOCS": {"node_id": "R_docs", "default_branch": BASE},
        },
        "iteration": {"title": "Iteration 4", "start": "2026-12-14"},
        "ending_iteration": ENDING,
        "config": {"path": str(team)},
    }
    run.p("facts.json").write_text(json.dumps(facts))
    monkeypatch.setattr(gh, "default_transport", lambda: world)
    real = REAL_GH  # not `gh.Gh`: a second run in one test would find the first run's patch there
    monkeypatch.setattr(
        "iterplan.ghmod.Gh", lambda cfg: real(cfg, sleep=lambda s: None)
    )
    monkeypatch.setattr(state, "utc_now", lambda: NOW)
    return run
