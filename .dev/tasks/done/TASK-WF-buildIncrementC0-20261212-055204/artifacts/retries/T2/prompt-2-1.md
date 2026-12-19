9a7e0d9aeb2485f70373b595f1090ab3a0aa390a
Review one task for spec compliance.

Task brief: ## Task 2: Build the fake transport, the loader helper, the environment guard and the recorded fixtures under `tests/skills/iteration_clickup/`

Depends on: Task 1

Create the test package `tests/skills/iteration_clickup/` with an empty `__init__.py`, and these helper modules (none named `test_*.py`):

`fake_clickup.py`, a callable with the signature of `urllib.request.urlopen(req, timeout)`, built like `FakeClickUp` in `tests/skills/test_clickup_claim.py` lines 101 to 157 (read it). It serves recorded response shapes by method and path, consumes forced statuses in order, raises `urllib.error.HTTPError` with an `X-RateLimit-Reset` or `Retry-After` header for a 429, can set `X-RateLimit-Remaining` and a `last_page` flag when a case asks, can raise `TimeoutError` and can serve an unreadable body, and records every request as method, path with query, body, and whether an `Authorization` header was present (never its value). It also offers helpers `calls(method=None)` and `writes()`.

`loader.py`, which puts the skill's `scripts/` folder on `sys.path` (found from the file's own location) and returns the imported modules `lib.clickup_api` and `iterclick`, so tests never patch `urllib` and never depend on the working directory.

`conftest.py` with an autouse fixture that, for every test module except `test_live_smoke.py`, removes `CLICKUP_API_TOKEN`, `ITERCLICK_LIVE_READ` and `ITERCLICK_LIVE_CONFIG` from the process environment before the test (with `monkeypatch.delenv(..., raising=False)`), so an exported token never reaches a test, as `tests/skills/test_clickup_claim.py` lines 160 to 168 do for its own variables.

`tests/skills/iteration_clickup/fixtures/recorded/` holding recorded response shapes as JSON, each with a made-up id: the token user (`GET /user`), a workspace roster (`GET /team`, members under `teams[].members[].user`), a page of tasks with and without `last_page`, a comments page of 25 and a short page, a list with statuses and their type (shape UNVERIFIED), a task with `subtasks` (shape UNVERIFIED), a 404 body and a 401 body, a task-not-found body. A file `fixtures/recorded/index.json` lists each fixture with its `source` (a file of this repository with line, the work report script's line, or "reference documentation read on 11 December 2026, shape UNVERIFIED until C-0 records it live") as section 14 requires ("How a fake transport works in tests"). Every id is a made-up string such as `task0001`, `list0001`, `team0001`, `user0001` (integer user ids from 9000001 upward); no real id of the design (the workspace, folder, list, Department or person ids of section 13.2) and no value starting `pk_` appears.

Acceptance criteria:
- Importing `tests.skills.iteration_clickup.fake_clickup` and calling the fake with a recorded `GET /user` request returns the fixture body, and a forced 429 raises an `HTTPError` whose headers carry the given `X-RateLimit-Reset`; `calls()` never holds an `Authorization` value.
- The guard is a plain function in `conftest.py`, `scrub_env(environ, module_name)`, that the autouse fixture calls on `os.environ`; `tests/skills/iteration_clickup/test_guard.py` calls it on a dict holding the three variables (made-up sentinel values, never a real token) and asserts all three are removed for a module named `test_probe_read.py`, and kept for a module named `test_live_smoke.py`; a second case asserts that inside `test_guard.py` itself, run under the `env -u` prefix, none of the three is present in `os.environ`.
- Every file under `fixtures/recorded/` parses as JSON, is listed in `index.json` with a `source`, and contains no string starting `pk_` and no id outside the made-up forms above; the folder holds at least the fixtures listed above (the scan asserts a minimum count of eleven files), so an empty folder fails; the scan that proves this is a test in Task 3's `test_api_facts.py`.

AC ids (in source order):
T2.AC1: Importing `tests.skills.iteration_clickup.fake_clickup` and calling the fake with a recorded `GET /user` request returns the fixture body, and a forced 429 raises an `HTTPError` whose headers carry the given `X-RateLimit-Reset`; `calls()` never holds an `Authorization` value.
T2.AC2: The guard is a plain function in `conftest.py`, `scrub_env(environ, module_name)`, that the autouse fixture calls on `os.environ`; `tests/skills/iteration_clickup/test_guard.py` calls it on a dict holding the three variables (made-up sentinel values, never a real token) and asserts all three are removed for a module named `test_probe_read.py`, and kept for a module named `test_live_smoke.py`; a second case asserts that inside `test_guard.py` itself, run under the `env -u` prefix, none of the three is present in `os.environ`.
T2.AC3: Every file under `fixtures/recorded/` parses as JSON, is listed in `index.json` with a `source`, and contains no string starting `pk_` and no id outside the made-up forms above; the folder holds at least the fixtures listed above (the scan asserts a minimum count of eleven files), so an empty folder fails; the scan that proves this is a test in Task 3's `test_api_facts.py`.
Global constraints: - The design that governs is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md`, sections 14 (scripts and library), 16 (tests), 18 (build increments, "C-0 read half" row and "Shipping C-0") and 19 (unverified facts); the file-table row for `data/api-surface.json` (line 273) is also binding. It is called "the design" below. Section numbers in this plan are the design's.
- Build only the read half of C-0. Do not build the write half: no `--scratch-list`, no scratch task, no delete, no `probe --cleanup`, no probe journal or probe run folder, no `probe-results.md`, no `probe-delete` line, no `lib/approvals.py`, no `test_no_delete_no_time.py`, no write part of `test_live_smoke.py`. Do not build C-1, C-2, C-3 or C-4: no command file, no `SKILL.md`, no `refs/`, no `templates/`, no other `lib/` module, no registration edit (`HOW-WE-WORK.md`, `WORKER-CONTRACT.md`, `CHANGELOG.md`, user guide, developer guide).
- No `DELETE` anywhere: the HTTP method `DELETE` is not in `METHODS`, there is no `delete_task` method and no `DELETE` row in `data/api-surface.json`. The write half adds all three.
- No live ClickUp call and no live GitHub call or write of any kind while building. Every test runs on a fake transport and a fake `gh` runner, with scrubbed fixtures whose ids are made up. The live read probe is a documented verb tested only on fixtures; it is not run.
- The ClickUp token variable (`CLICKUP_API_TOKEN`) is exported in the shell that runs this plan. So every command this plan runs (`uv run pytest`, `uv run ... iterclick.py`, `make lint`, `make test`, `make sync-dev`, `make verify-sync`) is run under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, and `tests/skills/iteration_clickup/conftest.py` also clears the three variables for every test except the one live smoke test (Task 2, Task 8). A command run without that prefix is a breach of the no-live-call limit.
- The token variable is never printed, written to a file, put in a prompt or put in a fixture. Its name is written in no file of the skill folder except `scripts/lib/clickup_api.py`. Tests may set it on the process environment with a made-up sentinel value only.
- The skill folder is `src/superclaude/skills/sc-iteration-clickup-protocol/`. Every file of this increment sits under its `scripts/` or `data/` subfolder: nothing at the top level of the folder (no `SKILL.md`, no `__init__.py`, no `.py`, `.json`, `.js` or `.ts` file), because the installer's own test of a skill folder looks at top-level files (Task 1). Tests sit under `tests/skills/iteration_clickup/`.
- Scripts import only the Python standard library and the skill's own `scripts/lib/`. Run Python only through `uv run` (for example `uv run pytest tests/skills/iteration_clickup -v`), never `python -m`, `pip` or a bare `python`.
- Every scan of the skill folder or of `scripts/` that a test makes skips `__pycache__` folders and `*.pyc` files.
- Accepted CI failures: the skill folder has no `SKILL.md` and no command, so `make verify-sync` and `lint-architecture` Check 2 are expected to fail on it until C-1 (Task 1, Task 9). Do not edit the `Makefile`, add a `SKILL.md` or add a command to make them pass. The later pull request step is told this in its own prompt and in the pull request body.
- No typing of a branch name into any file, skill or test. Do not edit `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` or its test.
- Notes carried from `.dev/brainstorms/20261210-iteration-clickup-skill/review/review-r1-4.md`, as notes and never as blocking work for this increment (all three concern the write half): the owner's statement that the scratch list is private is made once and not re-checked at cleanup; the sentence the owner approves says "only you" while the yes says "only the writer"; "hold the sentence" does not say whether the match is an exact substring or which refusal wins. Task 9 copies them into the result file.
- Plain English and no em dashes or en dashes in any file written. Never use a general-purpose agent to edit files.
Start sha: 9a7e0d9aeb2485f70373b595f1090ab3a0aa390a
Diff against the start snapshot: diff --git a/tests/skills/iteration_clickup/__init__.py b/tests/skills/iteration_clickup/__init__.py
new file mode 100644
index 000000000..e69de29bb
diff --git a/tests/skills/iteration_clickup/conftest.py b/tests/skills/iteration_clickup/conftest.py
new file mode 100644
index 000000000..5ade9c53a
--- /dev/null
+++ b/tests/skills/iteration_clickup/conftest.py
@@ -0,0 +1,20 @@
+"""Autouse guard for every test of this folder (see ``guard.py``)."""
+
+import os
+from pathlib import Path
+
+import pytest
+
+from .guard import (  # noqa: F401  (scrub_env is re-exported for test_guard.py)
+    apply_guard,
+    block_network,
+    scrub_env,
+)
+
+
+@pytest.fixture(autouse=True)
+def _iteration_clickup_guard(request, monkeypatch):
+    module_name = Path(str(request.node.fspath)).name
+    apply_guard(monkeypatch, os.environ, module_name)
+    block_network(monkeypatch, module_name)
+    yield
diff --git a/tests/skills/iteration_clickup/fake_clickup.py b/tests/skills/iteration_clickup/fake_clickup.py
new file mode 100644
index 000000000..c5b44554a
--- /dev/null
+++ b/tests/skills/iteration_clickup/fake_clickup.py
@@ -0,0 +1,203 @@
+"""A fake ClickUp transport with the signature of ``urllib.request.urlopen(req, timeout)``.
+
+Not a test module. Built like ``FakeClickUp`` in ``tests/skills/test_clickup_claim.py``
+(lines 101 to 157): it serves recorded response shapes by method and path, consumes forced
+answers in order, raises ``urllib.error.HTTPError`` with an ``X-RateLimit-Reset`` or
+``Retry-After`` header for a 429, can set ``X-RateLimit-Remaining`` on answers, can raise
+``TimeoutError`` or serve an unreadable body, and records every request (method, path,
+query, body, and whether an ``Authorization`` header was present, never its value).
+
+Routes: ``FakeClickUp(routes={("GET", "/user"): <answer>, ...})`` where the path has no
+query string and no ``/api/v2`` prefix, and an answer is one of
+
+- a ``dict`` or ``list`` (the JSON body, served every time),
+- a ``str`` (the name of a file under ``fixtures/recorded/``, e.g. ``"user.json"``),
+- a ``Response`` (body, status, headers),
+- a ``list`` of the above wrapped as ``Sequence([...])`` (served in order, the last one
+  repeating),
+- a callable ``f(request: dict) -> answer`` (for paging: it reads ``request["query"]``).
+
+A path segment in a route written as ``{name}`` matches any one segment.
+"""
+
+import email.message
+import io
+import json
+import urllib.error
+import urllib.parse
+from pathlib import Path
+
+RECORDED = Path(__file__).resolve().parent / "fixtures" / "recorded"
+PREFIX = "/api/v2"
+
+DEFAULT_ROUTES = {
+    ("GET", "/user"): "user.json",
+    ("GET", "/team"): "team.json",
+}
+
+
+class Response:
+    """One answer: a body (dict, list, bytes or str), a status and extra headers."""
+
+    def __init__(self, body=None, status=200, headers=None):
+        self.body = {} if body is None else body
+        self.status = status
+        self.headers = dict(headers or {})
+
+
+class Sequence:
+    """Answers served one per request, in order; the last one repeats."""
+
+    def __init__(self, answers):
+        self.answers = list(answers)
+
+
+class Forced:
+    """A forced answer consumed before routing: an HTTP error status, or a failure kind."""
+
+    def __init__(self, kind, status=None, headers=None):
+        self.kind = kind  # "http", "timeout", "urlerror", "bad_body", "pass"
+        self.status = status
+        self.headers = dict(headers or {})
+
+
+def http(status, **headers):
+    """A forced HTTP error, e.g. ``http(429, **{"X-RateLimit-Reset": "1000"})``."""
+    return Forced("http", status, headers)
+
+
+TIMEOUT = Forced("timeout")
+URLERROR = Forced("urlerror")
+BAD_BODY = Forced("bad_body")
+PASS = Forced("pass")
+
+
+def load_fixture(name):
+    return json.loads((RECORDED / name).read_text(encoding="utf-8"))
+
+
+class _Resp(io.BytesIO):
+    """What ``urlopen`` returns: readable, a context manager, with ``headers`` and ``status``."""
+
+    def __init__(self, raw, status=200, headers=None):
+        super().__init__(raw)
+        self.status = status
+        self.headers = email.message.Message()
+        for key, value in (headers or {}).items():
+            self.headers[key] = str(value)
+
+
+class FakeClickUp:
+    def __init__(self, routes=None, forced=None, remaining=None, reset=None):
+        self.routes = dict(DEFAULT_ROUTES)
+        self.routes.update(routes or {})
+        self.forced = list(forced or [])
+        self.remaining = remaining  # sets X-RateLimit-Remaining on 2xx answers when not None
+        self.reset = reset  # sets X-RateLimit-Reset on 2xx answers when not None
+        self.requests = []
+        self._served = {}
+
+    # --- recording ---------------------------------------------------------
+
+    def calls(self, method=None):
+        return [r for r in self.requests if method is None or r["method"] == method]
+
+    def writes(self):
+        return [r for r in self.requests if r["method"] in ("POST", "PUT", "DELETE")]
+
+    def paths(self, method=None):
+        return [r["path"] for r in self.calls(method)]
+
+    # --- the transport -----------------------------------------------------
+
+    def __call__(self, req, timeout=None):
+        parsed = urllib.parse.urlparse(req.full_url)
+        path = parsed.path[len(PREFIX) :] if parsed.path.startswith(PREFIX) else parsed.path
+        body = json.loads(req.data.decode("utf-8")) if req.data else None
+        record = {
+            "method": req.get_method(),
+            "path": path,
+            "query": parsed.query,
+            "params": urllib.parse.parse_qs(parsed.query),
+            "body": body,
+            "has_auth": req.get_header("Authorization") is not None,
+            "timeout": timeout,
+        }
+        self.requests.append(record)
+
+        if self.forced:
+            forced = self.forced.pop(0)
+            if forced.kind == "http":
+                raise urllib.error.HTTPError(
+                    req.full_url, forced.status, "error", _headers(forced.headers), io.BytesIO(b"{}")
+                )
+            if forced.kind == "timeout":
+                raise TimeoutError("timed out")
+            if forced.kind == "urlerror":
+                raise urllib.error.URLError("connection lost")
+            if forced.kind == "bad_body":
+                return _Resp(b"\xff\xfenot json", 200, self._rate_headers())
+            # "pass": fall through to the route
+
+        answer = self._route(record)
+        if isinstance(answer, Response):
+            if answer.status >= 400:
+                raise urllib.error.HTTPError(
+                    req.full_url, answer.status, "error", _headers(answer.headers), io.BytesIO(_encode(answer.body))
+                )
+            headers = dict(self._rate_headers())
+            headers.update(answer.headers)
+            return _Resp(_encode(answer.body), answer.status, headers)
+        return _Resp(_encode(answer), 200, self._rate_headers())
+
+    def _rate_headers(self):
+        headers = {}
+        if self.remaining is not None:
+            headers["X-RateLimit-Remaining"] = self.remaining
+        if self.reset is not None:
+            headers["X-RateLimit-Reset"] = self.reset
+        return headers
+
+    def _route(self, record):
+        key = self._match(record["method"], record["path"])
+        if key is None:
+            raise AssertionError(f"unexpected request {record['method']} {record['path']}")
+        answer = self.routes[key]
+        if isinstance(answer, Sequence):
+            index = self._served.get(key, 0)
+            self._served[key] = index + 1
+            answer = answer.answers[min(index, len(answer.answers) - 1)]
+        if callable(answer):
+            answer = answer(record)
+        if isinstance(answer, str):
+            answer = load_fixture(answer)
+        return answer
+
+    def _match(self, method, path):
+        if (method, path) in self.routes:
+            return (method, path)
+        parts = path.strip("/").split("/")
+        for route_method, route_path in self.routes:
+            if route_method != method:
+                continue
+            route_parts = route_path.strip("/").split("/")
+            if len(route_parts) == len(parts) and all(
+                (r.startswith("{") and r.endswith("}") and p) or r == p for r, p in zip(route_parts, parts)
+            ):
+                return (route_method, route_path)
+        return None
+
+
+def _headers(mapping):
+    headers = email.message.Message()
+    for key, value in mapping.items():
+        headers[key] = str(value)
+    return headers
+
+
+def _encode(body):
+    if isinstance(body, bytes):
+        return body
+    if isinstance(body, str):
+        return body.encode("utf-8")
+    return json.dumps(body).encode("utf-8")
diff --git a/tests/skills/iteration_clickup/fixtures/recorded/comments-page-25.json b/tests/skills/iteration_clickup/fixtures/recorded/comments-page-25.json
new file mode 100644
index 000000000..74f73119b
--- /dev/null
+++ b/tests/skills/iteration_clickup/fixtures/recorded/comments-page-25.json
@@ -0,0 +1,229 @@
+{
+  "comments": [
+    {
+      "id": "comm0001",
+      "comment_text": "Example comment number 1.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795999940000"
+    },
+    {
+      "id": "comm0002",
+      "comment_text": "Example comment number 2.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795999880000"
+    },
+    {
+      "id": "comm0003",
+      "comment_text": "Example comment number 3.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795999820000"
+    },
+    {
+      "id": "comm0004",
+      "comment_text": "Example comment number 4.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795999760000"
+    },
+    {
+      "id": "comm0005",
+      "comment_text": "Example comment number 5.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795999700000"
+    },
+    {
+      "id": "comm0006",
+      "comment_text": "Example comment number 6.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795999640000"
+    },
+    {
+      "id": "comm0007",
+      "comment_text": "Example comment number 7.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795999580000"
+    },
+    {
+      "id": "comm0008",
+      "comment_text": "Example comment number 8.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795999520000"
+    },
+    {
+      "id": "comm0009",
+      "comment_text": "Example comment number 9.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795999460000"
+    },
+    {
+      "id": "comm0010",
+      "comment_text": "Example comment number 10.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795999400000"
+    },
+    {
+      "id": "comm0011",
+      "comment_text": "Example comment number 11.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795999340000"
+    },
+    {
+      "id": "comm0012",
+      "comment_text": "Example comment number 12.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795999280000"
+    },
+    {
+      "id": "comm0013",
+      "comment_text": "Example comment number 13.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795999220000"
+    },
+    {
+      "id": "comm0014",
+      "comment_text": "Example comment number 14.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795999160000"
+    },
+    {
+      "id": "comm0015",
+      "comment_text": "Example comment number 15.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795999100000"
+    },
+    {
+      "id": "comm0016",
+      "comment_text": "Example comment number 16.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795999040000"
+    },
+    {
+      "id": "comm0017",
+      "comment_text": "Example comment number 17.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795998980000"
+    },
+    {
+      "id": "comm0018",
+      "comment_text": "Example comment number 18.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795998920000"
+    },
+    {
+      "id": "comm0019",
+      "comment_text": "Example comment number 19.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795998860000"
+    },
+    {
+      "id": "comm0020",
+      "comment_text": "Example comment number 20.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795998800000"
+    },
+    {
+      "id": "comm0021",
+      "comment_text": "Example comment number 21.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795998740000"
+    },
+    {
+      "id": "comm0022",
+      "comment_text": "Example comment number 22.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795998680000"
+    },
+    {
+      "id": "comm0023",
+      "comment_text": "Example comment number 23.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795998620000"
+    },
+    {
+      "id": "comm0024",
+      "comment_text": "Example comment number 24.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795998560000"
+    },
+    {
+      "id": "comm0025",
+      "comment_text": "Example comment number 25.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795998500000"
+    }
+  ]
+}
diff --git a/tests/skills/iteration_clickup/fixtures/recorded/comments-page-short.json b/tests/skills/iteration_clickup/fixtures/recorded/comments-page-short.json
new file mode 100644
index 000000000..9d56c5168
--- /dev/null
+++ b/tests/skills/iteration_clickup/fixtures/recorded/comments-page-short.json
@@ -0,0 +1,31 @@
+{
+  "comments": [
+    {
+      "id": "comm0026",
+      "comment_text": "Example comment number 26.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795998440000"
+    },
+    {
+      "id": "comm0027",
+      "comment_text": "Example comment number 27.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795998380000"
+    },
+    {
+      "id": "comm0028",
+      "comment_text": "Example comment number 28.",
+      "user": {
+        "id": 9000001,
+        "username": "Test User"
+      },
+      "date": "1795998320000"
+    }
+  ]
+}
diff --git a/tests/skills/iteration_clickup/fixtures/recorded/error-401.json b/tests/skills/iteration_clickup/fixtures/recorded/error-401.json
new file mode 100644
index 000000000..d77df5c03
--- /dev/null
+++ b/tests/skills/iteration_clickup/fixtures/recorded/error-401.json
@@ -0,0 +1 @@
+{"err": "Token invalid", "ECODE": "TEST_401"}
diff --git a/tests/skills/iteration_clickup/fixtures/recorded/error-404.json b/tests/skills/iteration_clickup/fixtures/recorded/error-404.json
new file mode 100644
index 000000000..54672b454
--- /dev/null
+++ b/tests/skills/iteration_clickup/fixtures/recorded/error-404.json
@@ -0,0 +1 @@
+{"err": "Route not found", "ECODE": "TEST_404"}
diff --git a/tests/skills/iteration_clickup/fixtures/recorded/error-task-not-found.json b/tests/skills/iteration_clickup/fixtures/recorded/error-task-not-found.json
new file mode 100644
index 000000000..73101d720
--- /dev/null
+++ b/tests/skills/iteration_clickup/fixtures/recorded/error-task-not-found.json
@@ -0,0 +1 @@
+{"err": "Task not found", "ECODE": "TEST_NOTFOUND"}
diff --git a/tests/skills/iteration_clickup/fixtures/recorded/index.json b/tests/skills/iteration_clickup/fixtures/recorded/index.json
new file mode 100644
index 000000000..3690efda2
--- /dev/null
+++ b/tests/skills/iteration_clickup/fixtures/recorded/index.json
@@ -0,0 +1,72 @@
+{
+  "schema": "iteration-clickup-fixtures/1",
+  "note": "Every id, name, e-mail and url in these files is made up. A fixture's shape is verified only when its source is a file of this repository or the work report script; a shape from reference documentation stays UNVERIFIED until the live read probe records it.",
+  "fixtures": [
+    {
+      "file": "user.json",
+      "call": "GET /user",
+      "shape": "verified",
+      "source": "tests/skills/test_clickup_claim.py:47-60 (the authorized-user answer, made-up values)"
+    },
+    {
+      "file": "team.json",
+      "call": "GET /team",
+      "shape": "verified",
+      "source": "installed:~/.claude/skills/agent-work-report-protocol/scripts/clickup.py:118-124 (teams[].members[].user)"
+    },
+    {
+      "file": "tasks-page-flag.json",
+      "call": "GET /team/{team_id}/task",
+      "shape": "verified",
+      "source": "tests/skills/test_clickup_claim.py:62-78 (task fields) and installed:~/.claude/skills/agent-work-report-protocol/scripts/clickup.py:127-136 (the last_page flag) and :100-101 (status.type, date_closed)"
+    },
+    {
+      "file": "tasks-page-last.json",
+      "call": "GET /team/{team_id}/task",
+      "shape": "verified",
+      "source": "installed:~/.claude/skills/agent-work-report-protocol/scripts/clickup.py:127-136 (last_page true) and :230-262 (parent, top_level_parent)"
+    },
+    {
+      "file": "comments-page-25.json",
+      "call": "GET /task/{task_id}/comment",
+      "shape": "verified",
+      "source": "installed:~/.claude/skills/agent-work-report-protocol/scripts/clickup.py:139-151 (newest first, 25 per page)"
+    },
+    {
+      "file": "comments-page-short.json",
+      "call": "GET /task/{task_id}/comment",
+      "shape": "verified",
+      "source": "installed:~/.claude/skills/agent-work-report-protocol/scripts/clickup.py:139-151 (a page of fewer than 25)"
+    },
+    {
+      "file": "list.json",
+      "call": "GET /list/{list_id}",
+      "shape": "UNVERIFIED",
+      "source": "reference documentation read on 11 December 2026, shape UNVERIFIED until C-0 records it live"
+    },
+    {
+      "file": "task-with-subtasks.json",
+      "call": "GET /task/{task_id}",
+      "shape": "UNVERIFIED",
+      "source": "reference documentation read on 11 December 2026, shape UNVERIFIED until C-0 records it live"
+    },
+    {
+      "file": "error-404.json",
+      "call": "any call, 404",
+      "shape": "UNVERIFIED",
+      "source": "made up for the 404 answer table of design section 14; the real body is UNVERIFIED until C-0 records it live"
+    },
+    {
+      "file": "error-401.json",
+      "call": "any call, 401",
+      "shape": "UNVERIFIED",
+      "source": "made up for the 401 answer table of design section 14; the real body is UNVERIFIED until C-0 records it live"
+    },
+    {
+      "file": "error-task-not-found.json",
+      "call": "GET /task/{task_id}, task not found",
+      "shape": "UNVERIFIED",
+      "source": "made up for the task-not-found answer of design section 14; the real body is UNVERIFIED until C-0 records it live"
+    }
+  ]
+}
diff --git a/tests/skills/iteration_clickup/fixtures/recorded/list.json b/tests/skills/iteration_clickup/fixtures/recorded/list.json
new file mode 100644
index 000000000..f9ac817f6
--- /dev/null
+++ b/tests/skills/iteration_clickup/fixtures/recorded/list.json
@@ -0,0 +1,11 @@
+{
+  "id": "list0001",
+  "name": "Example list",
+  "folder": {"id": "folder0001", "name": "Example folder"},
+  "space": {"id": "space0001"},
+  "statuses": [
+    {"id": "status0001", "status": "to do", "type": "open", "orderindex": 0},
+    {"id": "status0002", "status": "in progress", "type": "custom", "orderindex": 1},
+    {"id": "status0003", "status": "complete", "type": "closed", "orderindex": 2}
+  ]
+}
diff --git a/tests/skills/iteration_clickup/fixtures/recorded/task-with-subtasks.json b/tests/skills/iteration_clickup/fixtures/recorded/task-with-subtasks.json
new file mode 100644
index 000000000..cb59ebba8
--- /dev/null
+++ b/tests/skills/iteration_clickup/fixtures/recorded/task-with-subtasks.json
@@ -0,0 +1,37 @@
+{
+  "id": "parent0001",
+  "name": "Example parent task",
+  "status": {"status": "in progress", "type": "custom"},
+  "date_closed": null,
+  "creator": {"id": 9000001, "username": "Test User"},
+  "assignees": [{"id": 9000002, "username": "Second Person"}],
+  "parent": null,
+  "top_level_parent": null,
+  "markdown_description": "Parent task with a closed and an archived subtask.",
+  "url": "https://app.clickup.com/t/parent0001",
+  "list": {"id": "list0001"},
+  "custom_fields": [
+    {
+      "id": "00000000-0000-4000-8000-000000000001",
+      "name": "Department",
+      "type": "drop_down",
+      "value": "00000000-0000-4000-8000-000000000002"
+    }
+  ],
+  "subtasks": [
+    {
+      "id": "sub0001",
+      "name": "Example closed subtask",
+      "status": {"status": "closed", "type": "closed"},
+      "date_closed": "1796000000000",
+      "parent": "parent0001"
+    },
+    {
+      "id": "sub0002",
+      "name": "Example archived subtask",
+      "status": {"status": "complete", "type": "done"},
+      "date_closed": "1796000060000",
+      "parent": "parent0001"
+    }
+  ]
+}
diff --git a/tests/skills/iteration_clickup/fixtures/recorded/tasks-page-flag.json b/tests/skills/iteration_clickup/fixtures/recorded/tasks-page-flag.json
new file mode 100644
index 000000000..77c689a08
--- /dev/null
+++ b/tests/skills/iteration_clickup/fixtures/recorded/tasks-page-flag.json
@@ -0,0 +1,31 @@
+{
+  "tasks": [
+    {
+      "id": "task0001",
+      "name": "Example open task",
+      "status": {"status": "to do", "type": "open"},
+      "date_closed": null,
+      "creator": {"id": 9000001, "username": "Test User"},
+      "assignees": [{"id": 9000002, "username": "Second Person"}],
+      "parent": null,
+      "top_level_parent": null,
+      "markdown_description": "Tracks the example work.",
+      "url": "https://app.clickup.com/t/task0001",
+      "list": {"id": "list0001"}
+    },
+    {
+      "id": "task0002",
+      "name": "Example done task",
+      "status": {"status": "complete", "type": "done"},
+      "date_closed": "1796000000000",
+      "creator": {"id": 9000001, "username": "Test User"},
+      "assignees": [],
+      "parent": null,
+      "top_level_parent": null,
+      "markdown_description": "",
+      "url": "https://app.clickup.com/t/task0002",
+      "list": {"id": "list0001"}
+    }
+  ],
+  "last_page": false
+}
diff --git a/tests/skills/iteration_clickup/fixtures/recorded/tasks-page-last.json b/tests/skills/iteration_clickup/fixtures/recorded/tasks-page-last.json
new file mode 100644
index 000000000..5c672a65d
--- /dev/null
+++ b/tests/skills/iteration_clickup/fixtures/recorded/tasks-page-last.json
@@ -0,0 +1,18 @@
+{
+  "tasks": [
+    {
+      "id": "task0003",
+      "name": "Example subtask",
+      "status": {"status": "closed", "type": "closed"},
+      "date_closed": null,
+      "creator": {"id": 9000001, "username": "Test User"},
+      "assignees": [],
+      "parent": "task0001",
+      "top_level_parent": "task0001",
+      "markdown_description": "",
+      "url": "https://app.clickup.com/t/task0003",
+      "list": {"id": "list0001"}
+    }
+  ],
+  "last_page": true
+}
diff --git a/tests/skills/iteration_clickup/fixtures/recorded/team.json b/tests/skills/iteration_clickup/fixtures/recorded/team.json
new file mode 100644
index 000000000..32947c2c1
--- /dev/null
+++ b/tests/skills/iteration_clickup/fixtures/recorded/team.json
@@ -0,0 +1,19 @@
+{
+  "teams": [
+    {
+      "id": "team0001",
+      "name": "Example Workspace",
+      "members": [
+        {"user": {"id": 9000001, "username": "Test User", "email": "test.user@example.com"}},
+        {"user": {"id": 9000002, "username": "Second Person", "email": "second.person@example.com"}}
+      ]
+    },
+    {
+      "id": "team0002",
+      "name": "Other Workspace",
+      "members": [
+        {"user": {"id": 9000003, "username": "Third Person", "email": "third.person@example.com"}}
+      ]
+    }
+  ]
+}
diff --git a/tests/skills/iteration_clickup/fixtures/recorded/user.json b/tests/skills/iteration_clickup/fixtures/recorded/user.json
new file mode 100644
index 000000000..8423222a6
--- /dev/null
+++ b/tests/skills/iteration_clickup/fixtures/recorded/user.json
@@ -0,0 +1,10 @@
+{
+  "user": {
+    "id": 9000001,
+    "username": "Test User",
+    "email": "test.user@example.com",
+    "initials": "TU",
+    "week_start_day": 0,
+    "timezone": "UTC"
+  }
+}
diff --git a/tests/skills/iteration_clickup/guard.py b/tests/skills/iteration_clickup/guard.py
new file mode 100644
index 000000000..c413f40b8
--- /dev/null
+++ b/tests/skills/iteration_clickup/guard.py
@@ -0,0 +1,65 @@
+"""Environment and network guard for the iteration ClickUp tests.
+
+Not a test module. ``conftest.py`` re-exports ``scrub_env`` and calls ``apply_guard``
+from an autouse fixture, so an exported real token, or a live-read opt-in, never reaches a
+test, and no test can open a real network connection (a test that sets a made-up sentinel
+token and forgets the fake transport fails here instead of calling ClickUp).
+"""
+
+import socket
+
+GUARDED = ("CLICKUP_API_TOKEN", "ITERCLICK_LIVE_READ", "ITERCLICK_LIVE_CONFIG")
+LIVE_MODULE = "test_live_smoke.py"  # the one opt-in module the guard leaves alone
+
+
+def scrub_env(environ, module_name):
+    """Remove the guarded variables from ``environ``; return the names removed.
+
+    A plain function on a mapping: it never touches ``os.environ`` by itself. The module
+    named ``test_live_smoke.py`` is left alone (nothing removed, ``[]`` returned).
+    """
+    if module_name == LIVE_MODULE:
+        return []
+    removed = [name for name in GUARDED if name in environ]
+    for name in removed:
+        del environ[name]
+    return removed
+
+
+def apply_guard(monkeypatch, environ, module_name):
+    """Clear the guarded variables of ``environ`` for one test, restored when it ends.
+
+    The names to clear come from ``scrub_env`` run on a copy; the removal itself is
+    ``monkeypatch.delenv``, which undoes it, so the opt-in live smoke test still sees
+    its variables when a whole folder runs in file order.
+    """
+    names = scrub_env(dict(environ), module_name)
+    for name in names:
+        monkeypatch.delenv(name, raising=False)
+    return names
+
+
+def _refuse(self, *args, **kwargs):
+    raise RuntimeError("blocked by the test guard: a test tried to open a real network connection")
+
+
+def block_network(monkeypatch, module_name):
+    """Refuse every internet-family socket connect for one test (not for the live module)."""
+    if module_name == LIVE_MODULE:
+        return False
+    real_connect = socket.socket.connect
+    real_connect_ex = socket.socket.connect_ex
+
+    def connect(self, address):
+        if self.family in (socket.AF_INET, socket.AF_INET6):
+            _refuse(self)
+        return real_connect(self, address)
+
+    def connect_ex(self, address):
+        if self.family in (socket.AF_INET, socket.AF_INET6):
+            _refuse(self)
+        return real_connect_ex(self, address)
+
+    monkeypatch.setattr(socket.socket, "connect", connect)
+    monkeypatch.setattr(socket.socket, "connect_ex", connect_ex)
+    return True
diff --git a/tests/skills/iteration_clickup/idrules.py b/tests/skills/iteration_clickup/idrules.py
new file mode 100644
index 000000000..3fef003ab
--- /dev/null
+++ b/tests/skills/iteration_clickup/idrules.py
@@ -0,0 +1,88 @@
+"""The rule for "no real id" in recorded fixtures and probe output.
+
+Not a test module. Used by ``test_api_facts.py`` (the recorded fixtures) and
+``test_probe_read.py`` (every file the probe writes), so one rule serves both.
+
+A value passes only when every string, number and key in it is made up:
+
+- no ``pk_`` (a ClickUp personal token starts with it);
+- none of the real ids the design names (``REAL_IDS``), as a substring;
+- no UUID except the made-up form ``00000000-0000-4000-8000-0000000000NN``;
+- every token of letters and digits that holds a run of four or more digits is one of the
+  made-up forms ``<word>NNNN`` (``task0001``, ``list0001``, ``team0001``, ...), a made-up
+  integer from 9000001 to 9999999, or a 13-digit millisecond timestamp from 2023 to 2030.
+"""
+
+import re
+
+REAL_IDS = (
+    "14226392",  # the design's workspace (section 13.2)
+    "90174360968",  # its folder
+    "901715162567",  # its list
+    "95355439",  # an id of the design's section 13 file
+    "89277286",
+    "10716339",
+    "43bdc469-92f0-47b0-b4e0-b6f436734609",  # the Department field
+    "38f311fa-5331-415d-9839-e8028198f19b",  # its option
+)
+
+_FORM = re.compile(r"^(task|list|team|user|space|folder|status|field|opt|comm|tag|sub|parent|hidden|gone)[0-9]{4}$")
+_UUID = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
+_MADE_UP_UUID = re.compile(r"^00000000-0000-4000-8000-0000000000[0-9]{2}$")
+_TOKEN = re.compile(r"[A-Za-z0-9_]+")
+_FOUR_DIGITS = re.compile(r"[0-9]{4}")
+
+
+def _token_ok(token):
+    if _FORM.match(token):
+        return True
+    if token.isdigit():
+        value = int(token)
+        if 9000001 <= value <= 9999999:
+            return True
+        return len(token) == 13 and 1_672_531_200_000 <= value <= 1_924_991_999_000
+    return False
+
+
+def string_problems(text, strict=True):
+    """Return a list of problems found in one string.
+
+    ``strict=False`` checks only ``pk_`` and the real ids of the design (for a prose file such
+    as ``index.json``, which names dates and line numbers).
+    """
+    problems = []
+    if "pk_" in text:
+        problems.append("holds pk_")
+    for real in REAL_IDS:
+        if real in text:
+            problems.append("holds a real id of the design")
+    if not strict:
+        return problems
+    for uuid in _UUID.findall(text):
+        if not _MADE_UP_UUID.match(uuid):
+            problems.append("holds a uuid that is not the made-up form")
+    # a UUID has been judged above as a whole; its hyphen-separated parts are not tokens of their own
+    for token in _TOKEN.findall(_UUID.sub(" ", text)):
+        if _FOUR_DIGITS.search(token) and not _token_ok(token):
+            problems.append(f"holds the id-like token {token!r}")
+    return problems
+
+
+def problems(value, where="$", strict=True):
+    """Walk any JSON value (keys, strings, numbers); return ``(where, problem)`` pairs."""
+    found = []
+    if isinstance(value, dict):
+        for key, item in value.items():
+            found += [(f"{where}.{key}", p) for p in string_problems(str(key), strict)]
+            found += problems(item, f"{where}.{key}", strict)
+    elif isinstance(value, list):
+        for index, item in enumerate(value):
+            found += problems(item, f"{where}[{index}]", strict)
+    elif isinstance(value, bool) or value is None:
+        pass
+    elif isinstance(value, (int, float)):
+        text = str(int(value)) if float(value).is_integer() else str(value)
+        found += [(where, p) for p in string_problems(text, strict)]
+    elif isinstance(value, str):
+        found += [(where, p) for p in string_problems(value, strict)]
+    return found
diff --git a/tests/skills/iteration_clickup/loader.py b/tests/skills/iteration_clickup/loader.py
new file mode 100644
index 000000000..cd0207fd9
--- /dev/null
+++ b/tests/skills/iteration_clickup/loader.py
@@ -0,0 +1,43 @@
+"""Import the skill's scripts for the tests, from the file's own location.
+
+Not a test module. It puts the skill's ``scripts/`` folder first on ``sys.path`` (found
+from this file, never from the working directory) and returns the modules, so no test
+patches ``urllib`` and none depends on where pytest was started.
+"""
+
+import importlib
+import sys
+from pathlib import Path
+
+REPO = Path(__file__).resolve().parents[3]
+SKILL = REPO / "src/superclaude/skills/sc-iteration-clickup-protocol"
+SCRIPTS = SKILL / "scripts"
+DATA = SKILL / "data"
+FIXTURES = Path(__file__).resolve().parent / "fixtures"
+RECORDED = FIXTURES / "recorded"
+
+
+def _prepare():
+    folder = str(SCRIPTS)
+    if folder in sys.path:
+        sys.path.remove(folder)
+    sys.path.insert(0, folder)
+    # a different top-level package named "lib" imported earlier by another test must not win
+    for name in [n for n in sys.modules if n == "lib" or n.startswith("lib.")]:
+        paths = [str(p) for p in getattr(sys.modules[name], "__path__", [])]
+        origin = str(getattr(sys.modules[name], "__file__", "") or "")
+        if not any(p.startswith(folder) for p in paths) and not origin.startswith(folder):
+            del sys.modules[name]
+    importlib.invalidate_caches()
+
+
+def load_api():
+    """Return the module ``lib.clickup_api``."""
+    _prepare()
+    return importlib.import_module("lib.clickup_api")
+
+
+def load_iterclick():
+    """Return the module ``iterclick`` (the driver)."""
+    _prepare()
+    return importlib.import_module("iterclick")
diff --git a/tests/skills/iteration_clickup/test_guard.py b/tests/skills/iteration_clickup/test_guard.py
new file mode 100644
index 000000000..cab03a8fa
--- /dev/null
+++ b/tests/skills/iteration_clickup/test_guard.py
@@ -0,0 +1,170 @@
+"""The environment and network guard of this folder (``guard.py``, used by ``conftest.py``),
+and the cases that show the fake transport (``fake_clickup.py``) behaves as its callers need.
+
+Every value here is a made-up sentinel; no real token is ever read or set.
+"""
+
+import json
+import os
+import socket
+import urllib.error
+import urllib.request
+
+import pytest
+
+from .conftest import scrub_env
+from .fake_clickup import BAD_BODY, TIMEOUT, FakeClickUp, Response, Sequence, http, load_fixture
+from .guard import GUARDED, apply_guard, block_network
+
+SENTINEL = "sentinel-not-a-token"
+
+
+def _all_three():
+    return {name: SENTINEL for name in GUARDED}
+
+
+def test_scrub_env_removes_all_three_for_a_probe_module():
+    environ = _all_three()
+    environ["UNRELATED"] = "kept"
+    removed = scrub_env(environ, "test_probe_read.py")
+    assert sorted(removed) == sorted(GUARDED)
+    assert environ == {"UNRELATED": "kept"}
+
+
+def test_scrub_env_keeps_all_three_for_the_live_module():
+    environ = _all_three()
+    assert scrub_env(environ, "test_live_smoke.py") == []
+    assert environ == _all_three()
+
+
+def test_scrub_env_on_an_empty_mapping_removes_nothing():
+    environ = {}
+    assert scrub_env(environ, "test_guard.py") == []
+    assert environ == {}
+
+
+def test_none_of_the_three_is_in_the_environment_of_this_module():
+    # conftest.py's autouse fixture has run for this test: an exported real token or an
+    # exported live-read opt-in never reaches a test of this folder
+    assert not [name for name in GUARDED if name in os.environ]
+
+
+def test_apply_guard_restores_the_variables_when_a_test_ends():
+    with pytest.MonkeyPatch.context() as outer:
+        outer.setenv("CLICKUP_API_TOKEN", SENTINEL)
+        with pytest.MonkeyPatch.context() as inner:
+            names = apply_guard(inner, os.environ, "test_probe_read.py")
+            assert names == ["CLICKUP_API_TOKEN"]
+            assert "CLICKUP_API_TOKEN" not in os.environ
+        # the inner patch is undone: the variable is back (a plain deletion would not be undone)
+        assert os.environ["CLICKUP_API_TOKEN"] == SENTINEL
+
+
+def test_apply_guard_leaves_the_live_module_alone():
+    with pytest.MonkeyPatch.context() as outer:
+        outer.setenv("ITERCLICK_LIVE_READ", "1")
+        with pytest.MonkeyPatch.context() as inner:
+            assert apply_guard(inner, os.environ, "test_live_smoke.py") == []
+            assert os.environ["ITERCLICK_LIVE_READ"] == "1"
+
+
+def test_a_real_network_connection_is_refused():
+    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
+    try:
+        with pytest.raises(RuntimeError, match="blocked by the test guard"):
+            sock.connect(("127.0.0.1", 9))
+        with pytest.raises(RuntimeError, match="blocked by the test guard"):
+            sock.connect_ex(("127.0.0.1", 9))
+    finally:
+        sock.close()
+
+
+def test_a_local_socket_pair_still_works():
+    left, right = socket.socketpair()
+    try:
+        left.sendall(b"ok")
+        assert right.recv(2) == b"ok"
+    finally:
+        left.close()
+        right.close()
+
+
+def test_the_live_module_gets_no_network_block():
+    with pytest.MonkeyPatch.context() as mp:
+        assert block_network(mp, "test_live_smoke.py") is False
+        assert block_network(mp, "test_probe_read.py") is True
+
+
+# --- the fake transport ---------------------------------------------------------------
+
+
+def _get(fake, path, token=SENTINEL):
+    req = urllib.request.Request(f"https://api.clickup.com/api/v2{path}", method="GET")
+    if token:
+        req.add_header("Authorization", token)
+    with fake(req, timeout=30) as resp:
+        return json.loads(resp.read())
+
+
+def test_fake_serves_the_recorded_user_and_never_keeps_the_authorization_value():
+    fake = FakeClickUp()
+    assert _get(fake, "/user") == load_fixture("user.json")
+    assert fake.calls()[0]["has_auth"] is True
+    assert SENTINEL not in json.dumps(fake.requests)
+
+
+def test_fake_records_a_request_without_authorization_as_such():
+    fake = FakeClickUp()
+    _get(fake, "/user", token=None)
+    assert fake.calls("GET")[0]["has_auth"] is False
+
+
+def test_fake_forced_429_carries_the_reset_header_then_passes_through():
+    fake = FakeClickUp(forced=[http(429, **{"X-RateLimit-Reset": "1000"})])
+    with pytest.raises(urllib.error.HTTPError) as caught:
+        _get(fake, "/user")
+    assert caught.value.code == 429
+    assert caught.value.headers["X-RateLimit-Reset"] == "1000"
+    assert _get(fake, "/user")["user"]["id"] == 9000001  # the next call is served
+
+
+def test_fake_forced_timeout_and_unreadable_body():
+    fake = FakeClickUp(forced=[TIMEOUT, BAD_BODY])
+    with pytest.raises(TimeoutError):
+        _get(fake, "/user")
+    with pytest.raises(json.JSONDecodeError):
+        _get(fake, "/user")
+
+
+def test_fake_sets_the_remaining_header_when_asked():
+    fake = FakeClickUp(remaining="0", reset="2000")
+    req = urllib.request.Request("https://api.clickup.com/api/v2/user", method="GET")
+    with fake(req, timeout=30) as resp:
+        assert resp.headers["X-RateLimit-Remaining"] == "0"
+        assert resp.headers["X-RateLimit-Reset"] == "2000"
+
+
+def test_fake_paths_templates_sequences_and_writes():
+    fake = FakeClickUp(
+        routes={
+            ("GET", "/task/{task_id}"): Sequence([{"id": "task0001"}, Response({"id": "task0002"})]),
+            ("POST", "/task/{task_id}/comment"): {"id": "comm0001"},
+        }
+    )
+    assert _get(fake, "/task/task0009")["id"] == "task0001"
+    assert _get(fake, "/task/task0009")["id"] == "task0002"
+    assert _get(fake, "/task/task0009")["id"] == "task0002"  # the last one repeats
+    post = urllib.request.Request(
+        "https://api.clickup.com/api/v2/task/task0009/comment",
+        data=json.dumps({"comment_text": "hello"}).encode(),
+        method="POST",
+    )
+    with fake(post, timeout=30) as resp:
+        assert json.loads(resp.read()) == {"id": "comm0001"}
+    assert [r["path"] for r in fake.writes()] == ["/task/task0009/comment"]
+    assert fake.writes()[0]["body"] == {"comment_text": "hello"}
+
+
+def test_fake_refuses_a_request_nobody_routed():
+    with pytest.raises(AssertionError, match="unexpected request"):
+        _get(FakeClickUp(), "/list/list0001")

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/iteration_clickup/idrules.py b/tests/skills/iteration_clickup/idrules.py
index 101474e7a..3fef003ab 100644
--- a/tests/skills/iteration_clickup/idrules.py
+++ b/tests/skills/iteration_clickup/idrules.py
@@ -61,7 +61,8 @@ def string_problems(text, strict=True):
     for uuid in _UUID.findall(text):
         if not _MADE_UP_UUID.match(uuid):
             problems.append("holds a uuid that is not the made-up form")
-    for token in _TOKEN.findall(text):
+    # a UUID has been judged above as a whole; its hyphen-separated parts are not tokens of their own
+    for token in _TOKEN.findall(_UUID.sub(" ", text)):
         if _FOUR_DIGITS.search(token) and not _token_ok(token):
             problems.append(f"holds the id-like token {token!r}")
     return problems

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T2.AC3 at=tests/skills/iteration_clickup/idrules.py:64-66 anchor=tests/skills/iteration_clickup/idrules.py:10 chk=n,y,n,n family=idrules-uuid fix=remove the made-up UUIDs from the text before the token scan (idrules.py:61-66) first=A1 origin=new: idrules.string_problems(strict=True) rejects the fixture's own made-up UUIDs (the token loop splits 00000000-0000-4000-8000-000000000001 at the hyphens and _token_ok rejects every part), so the scan of task-with-subtasks.json cannot pass, against the module docstring that allows that form.

Saved-probe re-check hit locations (may be empty): tests/skills/iteration_clickup/idrules.py:30:_UUID = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
tests/skills/iteration_clickup/idrules.py:31:_MADE_UP_UUID = re.compile(r"^00000000-0000-4000-8000-0000000000[0-9]{2}$")
tests/skills/iteration_clickup/idrules.py:32:_TOKEN = re.compile(r"[A-Za-z0-9_]+")
tests/skills/iteration_clickup/idrules.py:33:_FOUR_DIGITS = re.compile(r"[0-9]{4}")
tests/skills/iteration_clickup/idrules.py:36:def _token_ok(token):
tests/skills/iteration_clickup/idrules.py:61:    for uuid in _UUID.findall(text):
tests/skills/iteration_clickup/idrules.py:62:        if not _MADE_UP_UUID.match(uuid):
tests/skills/iteration_clickup/idrules.py:65:    for token in _TOKEN.findall(_UUID.sub(" ", text)):
tests/skills/iteration_clickup/idrules.py:66:        if _FOUR_DIGITS.search(token) and not _token_ok(token):


Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
