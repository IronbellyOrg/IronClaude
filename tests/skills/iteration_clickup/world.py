"""A stateful fake ClickUp and a fake GitHub reader for the flow tests. Not a test module.

``World`` is a transport with the signature of ``urllib.request.urlopen(req, timeout)``: it keeps the tasks of one
list in memory, serves the calls of ``lib/clickup_api.py`` the way ClickUp shapes them, applies creates, updates and
comments, and records every request. ``lose_next_create`` applies the next create and then loses the reply.
``Gh`` is the runner of the GitHub reader. Every id, name and url here is made up.
"""

import email.message
import io
import json
import urllib.error
import urllib.parse
from types import SimpleNamespace

PREFIX = "/api/v2"
WORKSPACE, LIST = "9000101", "9000103"
DEPARTMENT = {
    "field_id": "00000000-0000-4000-8000-000000000001",
    "option_id": "00000000-0000-4000-8000-000000000002",
    "name": "Engineering",
}


class _Resp(io.BytesIO):
    def __init__(self, body):
        super().__init__(json.dumps(body).encode("utf-8"))
        self.headers = email.message.Message()


def _error(req, status):
    return urllib.error.HTTPError(
        req.full_url, status, "error", email.message.Message(), io.BytesIO(b"{}")
    )


class World:
    def __init__(self, open_word="to do", closed_word="done"):
        self.open_word, self.closed_word = open_word, closed_word
        self.tasks, self.comments, self.requests = {}, {}, []
        self.lose_next_create = False
        self.ignore_status_change = False  # a PUT answers ok but changes nothing
        self._next = 100

    # ---- the world
    def add(
        self,
        name,
        parent=None,
        description="",
        assignees=(),
        closed=False,
        status=None,
        **extra,
    ):
        self._next += 1
        tid = f"t{self._next}"
        word = status or (self.closed_word if closed else self.open_word)
        self.tasks[tid] = {
            "id": tid,
            "name": name,
            "parent": parent,
            "url": f"https://app.example.test/t/{tid}",
            "status": {
                "status": word,
                "type": "done" if word == self.closed_word else "open",
            },
            "markdown_description": description,
            "assignees": [{"id": a} for a in assignees],
            "tags": [],
            "custom_fields": [],
            "date_closed": None,
            **extra,
        }
        self.comments[tid] = []
        return tid

    def writes(self):
        return [r for r in self.requests if r["method"] != "GET"]

    def names(self):
        return sorted(t["name"] for t in self.tasks.values())

    # ---- the transport
    def __call__(self, req, timeout=None):
        parsed = urllib.parse.urlparse(req.full_url)
        path = parsed.path[len(PREFIX) :]
        method = req.get_method()
        body = json.loads(req.data.decode("utf-8")) if req.data else None
        self.requests.append(
            {
                "method": method,
                "path": path,
                "body": body,
                "has_auth": req.has_header("Authorization"),
            }
        )
        parts = path.strip("/").split("/")
        if (method, parts[0]) == ("GET", "user"):
            return _Resp({"user": {"id": 1}})
        if (method, parts[0]) == ("GET", "list"):
            return _Resp(
                {
                    "id": LIST,
                    "name": "Sample list",
                    "statuses": [
                        {"status": self.open_word, "type": "open"},
                        {"status": self.closed_word, "type": "done"},
                    ],
                }
            )
        if parts[0] == "team":
            return _Resp(
                {
                    "tasks": [self._view(t) for t in self.tasks.values()],
                    "last_page": True,
                }
            )
        if parts[0] == "list" and method == "POST":
            return self._create(req, body)
        if parts[0] == "task" and len(parts) == 2:
            task = self.tasks.get(parts[1])
            if task is None:
                raise _error(req, 404)
            if method == "PUT":
                word = body["status"]
                if not self.ignore_status_change:
                    task["status"] = {
                        "status": word,
                        "type": "done" if word == self.closed_word else "open",
                    }
                return _Resp({"id": task["id"]})
            return _Resp(self._view(task))
        if parts[0] == "task" and parts[2] == "comment":
            if method == "POST":
                self.comments[parts[1]].append(
                    {
                        "id": f"c{len(self.comments[parts[1]])}",
                        "date": str(len(self.comments[parts[1]])),
                        "comment_text": body["comment_text"],
                    }
                )
                return _Resp({"id": "c"})
            return _Resp({"comments": list(reversed(self.comments[parts[1]]))})
        raise AssertionError(f"unexpected request {method} {path}")

    def _create(self, req, body):
        tid = self.add(
            body["name"],
            parent=body.get("parent"),
            description=body.get("markdown_description", ""),
            assignees=body.get("assignees", []),
            status=body.get("status"),
        )
        task = self.tasks[tid]
        task["priority"] = {"id": str(body.get("priority")), "priority": "high"}
        task["due_date"] = str(body.get("due_date"))
        task["tags"] = [{"name": t} for t in body.get("tags", [])]
        task["custom_fields"] = [
            {
                "id": f["id"],
                "value": 2,  # ClickUp answers a drop-down with the option's position, not its id
                "type_config": {"options": [{"id": f["value"], "orderindex": 2}]},
            }
            for f in body.get("custom_fields", [])
        ]
        if self.lose_next_create:
            self.lose_next_create = False
            raise TimeoutError("the reply was lost")
        return _Resp({"id": tid, "url": task["url"]})

    def _view(self, task):
        view = dict(task)
        if view.get("parent") is None:
            view["parent"] = None
        return view


class Gh:
    """The runner of the GitHub reader: every issue is open and in its own repository, except the ones given."""

    def __init__(self, closed=None, failing=()):
        self.closed, self.failing, self.calls = dict(closed or {}), set(failing), []

    def __call__(self, argv, **kwargs):
        path = argv[2]
        self.calls.append(path)
        repo, number = path[len("repos/") :].split("/issues/")
        ref = f"{repo}#{number}"
        if ref in self.failing:
            return SimpleNamespace(returncode=1, stdout="")
        reason = self.closed.get(ref)
        body = {
            "state": "closed" if ref in self.closed else "open",
            "state_reason": reason,
            "repository_url": f"https://api.github.com/repos/{repo}",
            "assignees": [],
        }
        return SimpleNamespace(returncode=0, stdout=json.dumps(body))
