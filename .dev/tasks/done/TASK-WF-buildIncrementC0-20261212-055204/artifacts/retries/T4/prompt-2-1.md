9a39d9750502b07fa77e49367093d88981a0dbdc
Review one task for spec compliance.

Task brief: ## Task 4: Build the request core of `scripts/lib/clickup_api.py` with the no-row refusal, and its cases in `test_clickup_api.py`

Depends on: Task 2, Task 3

Create `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py`, standard library only, following design section 14 ("The one shared helper for ClickUp calls", rules 1 to 6 and the answer table), the file-table row of `data/api-surface.json` (design line 273) and the request function of `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` lines 73 to 133 (read; do not import it). Define: `API = "https://api.clickup.com/api/v2"`, `TIMEOUT_SECONDS = 30`; `METHODS = frozenset({"GET", "POST", "PUT"})` (the design's fourth method is added by the write half); `class ClickUpError(Exception)` with `reason` and `retry_at=None`; `token_present() -> bool` (set and not empty after strip, never returns the value); `env_without_token() -> dict` (a copy of `os.environ` without the token variable); `class Client(transport=urllib.request.urlopen, sleep=time.sleep, clock=time.monotonic, now=time.time, min_interval=1.0, surface=None)` with `request(method, path, body=None) -> dict` and `allow(writes: set[tuple[str, str]])`.

The no-row refusal: `surface` is a list of rows with `method` and `path` (a template with `{name}` segments); when it is `None` the client loads `data/api-surface.json` from the skill folder (found from the module's own location). `request` compares the method and the path without its query string to the rows (a `{name}` segment matches one non-empty segment); a call that matches no row raises `ClickUpError("not_allowed")` before the transport is called. The design names no reason word for this refusal and its reason list is closed, so `not_allowed` is reused; Task 9 records that as a deviation.

`request` behavior, each case a test in `tests/skills/iteration_clickup/test_clickup_api.py` beside a passing case: the token is read from the environment at the moment of the request and sent only in the `Authorization` header, with `Accept: application/json` and, with a body, `Content-Type: application/json`; exceptions are raised `from None` so none carries a header or body; a method outside `METHODS` (including `DELETE`, `PATCH`) raises `ValueError` before the transport is called; a path containing a time-entry segment (`/time`, `time_entries`, `time_in_status`) raises the same way; a call whose method and path match no row raises `not_allowed` before the transport; the answer table for `GET`, `POST` and `PUT` (2xx body, 2xx empty body gives `{}`, 401 and 403 give `auth`, 404 gives `http_404`, other 4xx gives `http_<code>`, 5xx gives `http_<code>` on a `GET` and `unknown` on a write, timeout or connection loss gives `network` on a `GET` and `unknown` on a write, unreadable body gives `bad_response` on a `GET` and `unknown` on a write); a `GET` 429 waits until the time `X-RateLimit-Reset` names plus one second measured with the injected `now`, else `Retry-After`, else 1 second, then retries once, and a second 429 gives `rate_limited`; a wait over 60 seconds is not slept and raises `rate_limited` with `retry_at` set to the earliest retry time; after any answer with `X-RateLimit-Remaining` 0 the next request first waits the same way; a 429 on a `POST` or `PUT` makes one call and gives `rate_limited`; a write is never resent after `unknown`; a write whose exact `(method, path)` is not in the set last passed to `allow()` raises `ClickUpError("not_allowed")` before the transport is called (path compared without the query string); two writes are at least `min_interval` apart on the injected `clock`; no traceback reaches output. Also add one static case that the token variable's name appears in no file under the skill folder except `scripts/lib/clickup_api.py` (skipping `__pycache__`).

Acceptance criteria:
- `uv run pytest tests/skills/iteration_clickup/test_clickup_api.py -v` (under the `env -u` prefix) passes for every case above, each beside a passing case, using only the fake transport and the fake `sleep`, `clock` and `now` (no real wait, no socket).
- `git check-ignore -v` prints nothing for `scripts/lib/clickup_api.py` and `git status` lists it as untracked, not ignored.
- A sentinel token set in the environment for a test appears in no exception text, no captured output and no recorded request value.
- `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` and `tests/skills/test_clickup_claim.py` are unchanged.

AC ids (in source order):
T4.AC1: `uv run pytest tests/skills/iteration_clickup/test_clickup_api.py -v` (under the `env -u` prefix) passes for every case above, each beside a passing case, using only the fake transport and the fake `sleep`, `clock` and `now` (no real wait, no socket).
T4.AC2: `git check-ignore -v` prints nothing for `scripts/lib/clickup_api.py` and `git status` lists it as untracked, not ignored.
T4.AC3: A sentinel token set in the environment for a test appears in no exception text, no captured output and no recorded request value.
T4.AC4: `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` and `tests/skills/test_clickup_claim.py` are unchanged.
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
Start sha: 9a39d9750502b07fa77e49367093d88981a0dbdc
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py
new file mode 100644
index 000000000..d99b0409c
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py
@@ -0,0 +1,231 @@
+"""The one shared helper for ClickUp calls (standard library only).
+
+Every HTTP request to ClickUp goes through ``Client.request``, and this is the only file
+that reads the token's environment variable. Rules, each pinned by a test:
+
+1. A closed method set: ``METHODS`` holds ``GET``, ``POST`` and ``PUT``. Any other method,
+   and any path with a time-entry segment, raises ``ValueError`` before the transport is
+   called, so logged time survives by construction.
+2. A call that matches no row of ``data/api-surface.json`` is refused with
+   ``ClickUpError("not_allowed")`` before the transport is called, and a write is sent
+   only when its exact ``(method, path)`` is in the set last passed to ``allow()``.
+3. No write is ever retried; a write that may have been applied raises ``unknown``.
+4. A 429 is retried only on a ``GET``: wait once, retry once, then ``rate_limited``.
+5. Two writes are at least ``min_interval`` apart on the injected clock.
+6. The transport is passed in (the signature of ``urllib.request.urlopen(req, timeout)``),
+   so a test passes a fake and nothing patches ``urllib``.
+
+The closed reason words of a ``ClickUpError`` are ``auth``, ``rate_limited``,
+``http_<code>``, ``network``, ``bad_response``, ``unknown``, ``not_found``,
+``inaccessible``, ``not_allowed`` and ``page_cap``. No exception carries a header, a body
+or the token (every raise is ``from None``).
+"""
+
+import http.client
+import json
+import os
+import time
+import urllib.error
+import urllib.parse
+import urllib.request
+from pathlib import Path
+
+API = "https://api.clickup.com/api/v2"
+TIMEOUT_SECONDS = 30
+METHODS = frozenset({"GET", "POST", "PUT"})
+MAX_WAIT_SECONDS = 60
+TOKEN_VARIABLE = "CLICKUP_API_TOKEN"
+
+_TIME_SEGMENTS = frozenset({"time", "time_entries", "time_in_status"})
+_SURFACE_FILE = Path(__file__).resolve().parents[2] / "data" / "api-surface.json"
+
+
+class ClickUpError(Exception):
+    """A failure reported by a closed reason word; ``retry_at`` is an epoch time or None."""
+
+    def __init__(self, reason, retry_at=None):
+        super().__init__(reason)
+        self.reason = reason
+        self.retry_at = retry_at
+
+
+def token_present():
+    """True when the token variable is set and not empty; never returns the value."""
+    return bool((os.environ.get(TOKEN_VARIABLE) or "").strip())
+
+
+def env_without_token():
+    """A copy of the environment without the token's variable (for one child process)."""
+    return {k: v for k, v in os.environ.items() if k != TOKEN_VARIABLE}
+
+
+def load_surface(path=None):
+    """The rows of ``data/api-surface.json`` (each has at least ``method`` and ``path``)."""
+    return json.loads(Path(path or _SURFACE_FILE).read_text(encoding="utf-8"))["rows"]
+
+
+def _template_matches(template, route):
+    wanted = template.strip("/").split("/")
+    got = route.strip("/").split("/")
+    return len(wanted) == len(got) and all(
+        (w.startswith("{") and w.endswith("}") and g) or w == g
+        for w, g in zip(wanted, got)
+    )
+
+
+def _header(headers, name):
+    try:
+        return headers.get(name)
+    except AttributeError:
+        return None
+
+
+class Client:
+    def __init__(
+        self,
+        transport=urllib.request.urlopen,
+        sleep=time.sleep,
+        clock=time.monotonic,
+        now=time.time,
+        min_interval=1.0,
+        surface=None,
+    ):
+        self._transport = transport
+        self._sleep = sleep
+        self._clock = clock
+        self._now = now
+        self._min_interval = min_interval
+        self._rows = load_surface() if surface is None else list(surface)
+        self._allowed = set()
+        self._last_write = None
+        self._resume_at = None  # epoch time before which no request is sent
+
+    # --- the allow-list ------------------------------------------------------
+
+    def allow(self, writes):
+        """Replace the set of exact ``(method, path)`` writes this step may send."""
+        self._allowed = {(method, path) for method, path in writes}
+
+    def _has_row(self, method, route):
+        return any(
+            row.get("method") == method and _template_matches(row["path"], route)
+            for row in self._rows
+        )
+
+    # --- one request ---------------------------------------------------------
+
+    def request(self, method, path, body=None):
+        """Send one request; return the decoded JSON body (``{}`` for an empty one)."""
+        if method not in METHODS:
+            raise ValueError(f"method {method!r} is not allowed")
+        route = path.partition("?")[0]
+        segments = route.split("/")
+        if _TIME_SEGMENTS & {s.lower() for s in segments}:
+            raise ValueError("a time-entry path is not allowed")
+        if not route.startswith("/") or any(s in ("", ".", "..") for s in segments[1:]):
+            raise ClickUpError("not_allowed")
+        if not self._has_row(method, route):
+            raise ClickUpError("not_allowed")
+        write = method != "GET"
+        if write and (method, route) not in self._allowed:
+            raise ClickUpError("not_allowed")
+        token = (os.environ.get(TOKEN_VARIABLE) or "").strip()
+        if not token:
+            raise ClickUpError("auth")
+
+        self._honor_pause()
+        if write:
+            self._pace()
+        data = None if body is None else json.dumps(body).encode("utf-8")
+        attempts = 1 if write else 2
+        for attempt in range(attempts):
+            req = urllib.request.Request(API + path, data=data, method=method)
+            req.add_header("Authorization", token)
+            req.add_header("Accept", "application/json")
+            if data is not None:
+                req.add_header("Content-Type", "application/json")
+            try:
+                with self._transport(req, timeout=TIMEOUT_SECONDS) as resp:
+                    raw = resp.read()
+                    headers = getattr(resp, "headers", None)
+            except urllib.error.HTTPError as exc:
+                self._on_http_error(method, exc, attempt, attempts)
+                continue  # a GET 429 that waited: retry once
+            except (
+                urllib.error.URLError,
+                TimeoutError,
+                OSError,
+                http.client.HTTPException,
+                # http.client refuses a header value it cannot send (an inner newline in the
+                # token) with a ValueError whose text holds that value: never let it out
+                ValueError,
+            ):
+                raise ClickUpError("unknown" if write else "network") from None
+            self._note_rate_limit(headers)
+            if not raw:
+                return {}
+            try:
+                return json.loads(raw.decode("utf-8"))
+            except (UnicodeDecodeError, ValueError):
+                raise ClickUpError("unknown" if write else "bad_response") from None
+        raise ClickUpError("rate_limited")  # pragma: no cover
+
+    def _on_http_error(self, method, exc, attempt, attempts):
+        """Raise the reason word for an HTTP error, or return after a GET 429 waited."""
+        code = exc.code
+        headers = exc.headers
+        try:
+            exc.close()
+        except Exception:  # noqa: BLE001  (closing a body must never hide the answer)
+            pass
+        write = method != "GET"
+        if code in (401, 403):
+            raise ClickUpError("auth") from None
+        if code == 429:
+            delay, retry_at = self._delay(headers)
+            if write or attempt + 1 >= attempts or delay > MAX_WAIT_SECONDS:
+                raise ClickUpError("rate_limited", retry_at) from None
+            self._sleep(delay)
+            return
+        if code >= 500:
+            raise ClickUpError("unknown" if write else f"http_{code}") from None
+        raise ClickUpError(f"http_{code}") from None
+
+    # --- rate limit and pacing -------------------------------------------------
+
+    def _delay(self, headers):
+        """``(seconds to wait, epoch time to retry at)`` from the answer's headers: until
+        the time ``X-RateLimit-Reset`` names plus one second, else ``Retry-After``, else 1."""
+        now = self._now()
+        try:
+            delay = max(0.0, float(_header(headers, "X-RateLimit-Reset")) + 1 - now)
+        except (TypeError, ValueError):
+            try:
+                delay = max(0.0, float(_header(headers, "Retry-After")))
+            except (TypeError, ValueError):
+                delay = 1.0
+        return delay, now + delay
+
+    def _note_rate_limit(self, headers):
+        """After an answer with ``X-RateLimit-Remaining`` 0, the next request waits."""
+        if str(_header(headers, "X-RateLimit-Remaining")) == "0":
+            self._resume_at = self._delay(headers)[1]
+
+    def _honor_pause(self):
+        if self._resume_at is None:
+            return
+        remaining = self._resume_at - self._now()
+        if remaining <= 0:
+            self._resume_at = None
+        elif remaining > MAX_WAIT_SECONDS:
+            raise ClickUpError("rate_limited", self._resume_at) from None
+        else:
+            self._sleep(remaining)
+            self._resume_at = None
+
+    def _pace(self):
+        if self._last_write is not None:
+            wait = self._min_interval - (self._clock() - self._last_write)
+            if wait > 0:
+                self._sleep(wait)
+        self._last_write = self._clock()
diff --git a/tests/skills/iteration_clickup/test_clickup_api.py b/tests/skills/iteration_clickup/test_clickup_api.py
new file mode 100644
index 000000000..63ef56f72
--- /dev/null
+++ b/tests/skills/iteration_clickup/test_clickup_api.py
@@ -0,0 +1,580 @@
+"""``lib/clickup_api.py``: the one shared helper for ClickUp calls (design section 14).
+
+Every case runs on the fake transport and fake ``sleep``, ``clock`` and ``now``: no real
+wait and no socket. The token is a made-up sentinel. Each refusal or failure case sits beside
+a passing case.
+"""
+
+import json
+import shutil
+
+import pytest
+
+from .fake_clickup import (
+    BAD_BODY,
+    TIMEOUT,
+    URLERROR,
+    FakeClickUp,
+    Response,
+    http,
+)
+from .loader import SKILL, load_api
+
+api = load_api()
+
+TOKEN = "sentinel-made-up-token"
+NOW = 1_000_000.0  # a made-up epoch time for the injected ``now``
+
+
+class FakeTime:
+    """Fake ``sleep``, ``clock`` and ``now`` that move together and record every sleep."""
+
+    def __init__(self):
+        self.epoch = NOW
+        self.mono = 100.0
+        self.sleeps = []
+
+    def now(self):
+        return self.epoch
+
+    def clock(self):
+        return self.mono
+
+    def sleep(self, seconds):
+        self.sleeps.append(seconds)
+        self.epoch += seconds
+        self.mono += seconds
+
+
+ROUTES = {
+    ("GET", "/user"): {"user": {"id": 9000001}},
+    ("GET", "/task/{task_id}"): {"id": "task0001"},
+    ("POST", "/list/{list_id}/task"): {"id": "task0002"},
+    ("PUT", "/task/{task_id}"): {"id": "task0001"},
+    ("POST", "/task/{task_id}/comment"): {"id": "comm0001"},
+}
+WRITE_ALLOW = {
+    ("POST", "/list/list0001/task"),
+    ("PUT", "/task/task0001"),
+    ("POST", "/task/task0001/comment"),
+}
+REQUESTS = {
+    "GET": ("GET", "/task/task0001", None),
+    "POST": ("POST", "/list/list0001/task", {"name": "Example"}),
+    "PUT": ("PUT", "/task/task0001", {"name": "Example"}),
+}
+
+
+@pytest.fixture
+def token(monkeypatch):
+    monkeypatch.setenv("CLICKUP_API_TOKEN", TOKEN)
+    return TOKEN
+
+
+def build(fake=None, forced=None, **client_kwargs):
+    """A client on a fake transport and fake time; ``(client, fake, time)``."""
+    fake = fake or FakeClickUp(routes=ROUTES, forced=forced)
+    ft = FakeTime()
+    client = api.Client(
+        transport=fake, sleep=ft.sleep, clock=ft.clock, now=ft.now, **client_kwargs
+    )
+    client.allow(WRITE_ALLOW)
+    return client, fake, ft
+
+
+def send(client, kind):
+    method, path, body = REQUESTS[kind]
+    return client.request(method, path, body)
+
+
+def reason_of(client, kind):
+    with pytest.raises(api.ClickUpError) as caught:
+        send(client, kind)
+    return caught.value
+
+
+# --- the module's small public surface --------------------------------------------------
+
+
+def test_methods_are_exactly_get_post_put():
+    assert api.METHODS == frozenset({"GET", "POST", "PUT"})
+    assert api.API == "https://api.clickup.com/api/v2"
+    assert api.TIMEOUT_SECONDS == 30
+
+
+@pytest.mark.parametrize("value, expected", [(TOKEN, True), ("", False), ("  ", False)])
+def test_token_present_reads_the_variable_and_never_returns_it(
+    monkeypatch, value, expected
+):
+    monkeypatch.setenv("CLICKUP_API_TOKEN", value)
+    result = api.token_present()
+    assert result is expected
+    assert TOKEN not in repr(result)
+
+
+def test_token_present_is_false_when_the_variable_is_unset():
+    assert api.token_present() is False
+
+
+def test_env_without_token_is_a_copy_without_the_variable(token, monkeypatch):
+    monkeypatch.setenv("SOME_OTHER_VARIABLE", "kept")
+    env = api.env_without_token()
+    assert "CLICKUP_API_TOKEN" not in env
+    assert env["SOME_OTHER_VARIABLE"] == "kept"
+    import os
+
+    assert os.environ["CLICKUP_API_TOKEN"] == TOKEN  # the copy left the real one alone
+    env["SOME_OTHER_VARIABLE"] = "changed"
+    assert os.environ["SOME_OTHER_VARIABLE"] == "kept"
+
+
+def test_clickup_error_carries_a_reason_and_an_optional_retry_time():
+    plain = api.ClickUpError("auth")
+    assert (plain.reason, plain.retry_at, str(plain)) == ("auth", None, "auth")
+    waiting = api.ClickUpError("rate_limited", retry_at=12.5)
+    assert waiting.retry_at == 12.5
+
+
+# --- headers, the token and what an error may carry ---------------------------------------
+
+
+class Capture(FakeClickUp):
+    """The fake, also keeping each ``urllib`` request so a case can read its headers."""
+
+    def __init__(self, *args, **kwargs):
+        super().__init__(*args, **kwargs)
+        self.reqs = []
+
+    def __call__(self, req, timeout=None):
+        self.reqs.append(req)
+        return super().__call__(req, timeout)
+
+
+def test_token_goes_only_in_the_authorization_header_with_the_other_headers(token):
+    fake = Capture(routes=ROUTES)
+    client, _, _ = build(fake)
+    send(client, "GET")
+    send(client, "POST")
+    get, post = fake.reqs
+    assert get.get_header("Authorization") == TOKEN
+    assert get.get_header("Accept") == "application/json"
+    assert get.get_header("Content-type") is None  # no body, no content type
+    assert post.get_header("Authorization") == TOKEN
+    assert post.get_header("Content-type") == "application/json"
+    assert json.loads(post.data) == {"name": "Example"}
+    assert [r["timeout"] for r in fake.requests] == [30, 30]
+    others = [v for r in fake.reqs for k, v in r.header_items() if k != "Authorization"]
+    assert TOKEN not in " ".join(others) and TOKEN not in (get.full_url + post.full_url)
+
+
+def test_token_is_read_at_the_moment_of_the_request(monkeypatch):
+    fake = Capture(routes=ROUTES)
+    client, _, _ = build(fake)
+    monkeypatch.setenv("CLICKUP_API_TOKEN", "first-sentinel")
+    send(client, "GET")
+    monkeypatch.setenv("CLICKUP_API_TOKEN", "second-sentinel")
+    send(client, "GET")
+    assert [r.get_header("Authorization") for r in fake.reqs] == [
+        "first-sentinel",
+        "second-sentinel",
+    ]
+
+
+def test_no_token_is_auth_and_no_call_is_made(monkeypatch, token):
+    client, fake, _ = build()
+    assert send(client, "GET") == {"id": "task0001"}  # the passing case beside it
+    monkeypatch.delenv("CLICKUP_API_TOKEN")
+    error = reason_of(client, "GET")
+    assert error.reason == "auth"
+    assert len(fake.requests) == 1  # only the first call was made
+
+
+@pytest.mark.parametrize("kind", ["GET", "POST", "PUT"])
+def test_an_error_carries_no_token_header_body_or_traceback_chain(token, kind):
+    client, fake, _ = build(forced=[http(500, **{"X-Secret-Header": TOKEN})])
+    error = reason_of(client, kind)
+    assert TOKEN not in str(error) and TOKEN not in repr(error)
+    assert error.__cause__ is None and error.__suppress_context__ is True
+    assert TOKEN not in json.dumps(fake.requests)
+
+
+def test_the_sentinel_token_reaches_no_output(token, capsys):
+    client, fake, _ = build(forced=[TIMEOUT, BAD_BODY])
+    for _ in range(2):
+        with pytest.raises(api.ClickUpError):
+            send(client, "GET")
+    send(client, "GET")
+    out, err = capsys.readouterr()
+    assert TOKEN not in out and TOKEN not in err
+    assert TOKEN not in json.dumps(fake.requests)
+
+
+class RefusingTransport:
+    """A transport that, like http.client, refuses a header value with a ValueError whose
+    text holds that value."""
+
+    def __call__(self, req, timeout=None):
+        raise ValueError(f"Invalid header value {req.get_header('Authorization')!r}")
+
+
+@pytest.mark.parametrize("kind, reason", [("GET", "network"), ("POST", "unknown")])
+def test_a_value_error_holding_the_header_is_wrapped_without_the_token(
+    token, kind, reason
+):
+    client, _, _ = build(RefusingTransport())
+    error = reason_of(client, kind)
+    assert error.reason == reason
+    assert TOKEN not in str(error) and TOKEN not in repr(error)
+    assert error.__cause__ is None and error.__suppress_context__ is True
+    # the passing case beside it: the same call on a transport that answers
+    fake_client, _, _ = build()
+    assert send(fake_client, kind)
+
+
+def test_a_token_with_an_inner_newline_never_escapes_on_the_real_transport(monkeypatch):
+    # http.client refuses the header before any connection is opened (and the guard of this
+    # folder would refuse a connection anyway)
+    secret = "sentinel-first-line\nsentinel-second-line"
+    monkeypatch.setenv("CLICKUP_API_TOKEN", secret)
+    client = api.Client()
+    with pytest.raises(api.ClickUpError) as caught:
+        client.request("GET", "/user")
+    assert caught.value.reason == "network"
+    for part in secret.split("\n"):
+        assert part not in str(caught.value) and part not in repr(caught.value)
+    assert caught.value.__cause__ is None and caught.value.__suppress_context__
+
+
+# --- the closed method set and the time-entry refusal ---------------------------------------
+
+
+@pytest.mark.parametrize("method", ["DELETE", "PATCH", "HEAD", "get"])
+def test_a_method_outside_the_set_raises_before_the_transport(token, method):
+    client, fake, _ = build()
+    assert send(client, "GET")  # the passing case: a method inside the set goes out
+    with pytest.raises(ValueError):
+        client.request(method, "/task/task0001")
+    assert len(fake.requests) == 1
+
+
+@pytest.mark.parametrize(
+    "path",
+    [
+        "/task/task0001/time",
+        "/team/team0001/time_entries",
+        "/task/task0001/time_in_status",
+        "/team/team0001/time_entries/current",
+        "/task/task0001/Time",
+    ],
+)
+def test_a_time_entry_path_raises_before_the_transport(token, path):
+    client, fake, _ = build()
+    assert client.request("GET", "/task/task0001")  # the passing case
+    with pytest.raises(ValueError):
+        client.request("GET", path)
+    assert len(fake.requests) == 1
+
+
+# --- a call with no row, and the allow-list of writes ---------------------------------------
+
+
+@pytest.mark.parametrize(
+    "method, path",
+    [
+        ("GET", "/folder/folder0001"),
+        ("GET", "/user/extra"),
+        ("GET", "/user/"),
+        ("GET", "user"),
+        ("GET", "/task/../team"),
+        ("GET", "/task/./task0001"),
+        ("GET", "/task//comment"),
+        ("POST", "/user"),
+        ("PUT", "/list/list0001"),
+        ("POST", "/team/team0001/task"),
+    ],
+)
+def test_a_call_that_matches_no_row_is_not_allowed_before_the_transport(
+    token, method, path
+):
+    client, fake, _ = build()
+    assert send(client, "GET")  # the passing case: a call with a row goes out
+    client.allow({(method, path)})  # even an allowed write needs a row
+    with pytest.raises(api.ClickUpError) as caught:
+        client.request(method, path, {} if method != "GET" else None)
+    assert caught.value.reason == "not_allowed"
+    assert len(fake.requests) == 1
+
+
+def test_an_injected_surface_replaces_the_file(token):
+    rows = [{"method": "GET", "path": "/thing/{id}"}]
+    fake = FakeClickUp(routes={("GET", "/thing/{id}"): {"ok": True}})
+    client = api.Client(transport=fake, surface=rows)
+    assert client.request("GET", "/thing/abc") == {"ok": True}
+    with pytest.raises(api.ClickUpError) as caught:
+        client.request(
+            "GET", "/user"
+        )  # a row of the real file, absent from this surface
+    assert caught.value.reason == "not_allowed"
+
+
+def test_a_segment_template_matches_one_non_empty_segment_only(token):
+    client, fake, _ = build()
+    assert client.request("GET", "/task/task0001")
+    for path in ("/task", "/task/a/b"):
+        with pytest.raises(api.ClickUpError) as caught:
+            client.request("GET", path)
+        assert caught.value.reason == "not_allowed"
+
+
+@pytest.mark.parametrize("kind", ["POST", "PUT"])
+def test_a_write_outside_the_allow_list_is_not_allowed_before_the_transport(
+    token, kind
+):
+    client, fake, _ = build()
+    assert send(client, kind)  # the passing case: the exact entry is allowed
+    method, path, body = REQUESTS[kind]
+    client.allow(set())
+    with pytest.raises(api.ClickUpError) as caught:
+        client.request(method, path, body)
+    assert caught.value.reason == "not_allowed"
+    client.allow(
+        {(method, path.replace("0001", "0009"))}
+    )  # another id is another entry
+    with pytest.raises(api.ClickUpError):
+        client.request(method, path, body)
+    assert len(fake.requests) == 1
+
+
+def test_the_allow_list_compares_the_path_without_its_query(token):
+    client, fake, _ = build()
+    assert client.request("PUT", "/task/task0001?custom_task_ids=false", {"a": 1})
+    assert fake.requests[0]["query"] == "custom_task_ids=false"
+
+
+def test_allow_replaces_the_set_it_does_not_add_to(token):
+    client, fake, _ = build()
+    client.allow({("PUT", "/task/task0001")})
+    with pytest.raises(api.ClickUpError):
+        client.request("POST", "/list/list0001/task", {})
+    assert not fake.requests
+
+
+# --- the answer table -------------------------------------------------------------------------
+
+
+@pytest.mark.parametrize("kind", ["GET", "POST", "PUT"])
+def test_a_2xx_answer_gives_the_body_and_an_empty_one_gives_an_empty_dict(token, kind):
+    method, path, _ = REQUESTS[kind]
+    client, _, _ = build()
+    assert send(client, kind)  # a JSON body comes back
+    fake = FakeClickUp(routes={(method, path): Response(b"")})
+    client, _, _ = build(fake)
+    assert send(client, kind) == {}
+
+
+@pytest.mark.parametrize(
+    "status, get, write",
+    [
+        (401, "auth", "auth"),
+        (403, "auth", "auth"),
+        (404, "http_404", "http_404"),
+        (400, "http_400", "http_400"),
+        (418, "http_418", "http_418"),
+        (500, "http_500", "unknown"),
+        (503, "http_503", "unknown"),
+    ],
+)
+@pytest.mark.parametrize("kind", ["GET", "POST", "PUT"])
+def test_an_http_error_status_gives_the_table_reason(token, kind, status, get, write):
+    client, fake, _ = build(forced=[http(status)])
+    expected = get if kind == "GET" else write
+    assert reason_of(client, kind).reason == expected
+    assert len(fake.requests) == 1  # no retry, a GET included
+    assert send(client, kind)  # the passing case: the same call, served, succeeds
+
+
+@pytest.mark.parametrize("kind", ["GET", "POST", "PUT"])
+def test_a_timeout_connection_loss_or_unreadable_body(token, kind):
+    get = {"timeout": "network", "lost": "network", "body": "bad_response"}
+    write = {"timeout": "unknown", "lost": "unknown", "body": "unknown"}
+    forced = {"timeout": TIMEOUT, "lost": URLERROR, "body": BAD_BODY}
+    for name, item in forced.items():
+        client, fake, _ = build(forced=[item])
+        expected = get[name] if kind == "GET" else write[name]
+        assert reason_of(client, kind).reason == expected, name
+        assert len(fake.requests) == 1
+        assert send(client, kind)  # the passing case beside it
+
+
+@pytest.mark.parametrize("item", [TIMEOUT, URLERROR, BAD_BODY, http(500)])
+@pytest.mark.parametrize("kind", ["POST", "PUT"])
+def test_a_write_that_may_have_been_applied_is_never_resent(token, kind, item):
+    # RC2: a resent POST would create a duplicate task
+    client, fake, ft = build(forced=[item])
+    assert reason_of(client, kind).reason == "unknown"
+    assert len(fake.writes()) == 1
+    assert ft.sleeps == []
+
+
+# --- rate limits ----------------------------------------------------------------------------
+
+
+def test_a_get_429_then_success_makes_two_calls(token):
+    client, fake, ft = build(forced=[http(429, **{"Retry-After": "3"})])
+    assert send(client, "GET") == {"id": "task0001"}
+    assert len(fake.calls("GET")) == 2
+    assert ft.sleeps == [3.0]
+
+
+def test_two_get_429s_give_rate_limited(token):
+    client, fake, _ = build(forced=[http(429), http(429)])
+    error = reason_of(client, "GET")
+    assert error.reason == "rate_limited"
+    assert len(fake.requests) == 2
+
+
+def test_a_get_429_waits_until_the_reset_time_plus_one_second_on_the_fake_now(token):
+    client, fake, ft = build(
+        forced=[http(429, **{"X-RateLimit-Reset": str(int(NOW) + 5)})]
+    )
+    send(client, "GET")
+    assert ft.sleeps == [6.0]
+
+
+def test_a_get_429_uses_retry_after_when_the_reset_header_is_unreadable(token):
+    client, _, ft = build(
+        forced=[http(429, **{"X-RateLimit-Reset": "soon", "Retry-After": "4"})]
+    )
+    send(client, "GET")
+    assert ft.sleeps == [4.0]
+
+
+def test_a_get_429_with_no_headers_waits_one_second(token):
+    client, _, ft = build(forced=[http(429)])
+    send(client, "GET")
+    assert ft.sleeps == [1.0]
+
+
+def test_a_wait_over_60_seconds_is_not_slept_and_sets_retry_at(token):
+    client, fake, ft = build(
+        forced=[http(429, **{"X-RateLimit-Reset": str(int(NOW) + 100)})]
+    )
+    error = reason_of(client, "GET")
+    assert error.reason == "rate_limited"
+    assert error.retry_at == NOW + 101
+    assert ft.sleeps == [] and len(fake.requests) == 1
+
+
+def test_a_wait_of_exactly_60_seconds_is_slept(token):
+    client, _, ft = build(
+        forced=[http(429, **{"X-RateLimit-Reset": str(int(NOW) + 59)})]
+    )
+    send(client, "GET")
+    assert ft.sleeps == [60.0]
+
+
+@pytest.mark.parametrize("kind", ["POST", "PUT"])
+def test_a_429_on_a_post_or_put_makes_one_call_and_is_not_slept(token, kind):
+    client, fake, ft = build(forced=[http(429, **{"Retry-After": "3"})])
+    error = reason_of(client, kind)
+    assert error.reason == "rate_limited"
+    assert len(fake.requests) == 1 and ft.sleeps == []
+
+
+def test_an_answer_with_remaining_zero_makes_the_next_request_wait(token):
+    fake = FakeClickUp(routes=ROUTES, remaining="0", reset=str(int(NOW) + 10))
+    client, _, ft = build(fake)
+    send(client, "GET")
+    assert ft.sleeps == []  # the answer itself came back at once
+    send(client, "GET")
+    assert ft.sleeps == [11.0]
+    send(client, "GET")
+    # the answer still says remaining 0 with the same reset time, which has now passed:
+    # nothing more to wait for
+    assert ft.sleeps == [11.0]
+
+
+def test_an_answer_with_remaining_above_zero_makes_no_wait(token):
+    fake = FakeClickUp(routes=ROUTES, remaining="5", reset=str(int(NOW) + 10))
+    client, _, ft = build(fake)
+    send(client, "GET")
+    send(client, "GET")
+    assert ft.sleeps == []
+
+
+def test_a_remaining_zero_wait_over_60_seconds_is_not_slept(token):
+    fake = FakeClickUp(routes=ROUTES, remaining="0", reset=str(int(NOW) + 100))
+    client, _, ft = build(fake)
+    send(client, "GET")
+    with pytest.raises(api.ClickUpError) as caught:
+        send(client, "GET")
+    assert caught.value.reason == "rate_limited"
+    assert caught.value.retry_at == NOW + 101
+    assert ft.sleeps == [] and len(fake.requests) == 1  # the second call never left
+
+
+def test_a_remaining_zero_wait_that_has_already_passed_is_not_slept(token):
+    fake = FakeClickUp(routes=ROUTES, remaining="0", reset=str(int(NOW) + 10))
+    client, _, ft = build(fake)
+    send(client, "GET")
+    ft.epoch += 30  # time passes by itself
+    send(client, "GET")
+    assert ft.sleeps == []
+
+
+# --- pacing -----------------------------------------------------------------------------------
+
+
+def test_two_writes_are_at_least_min_interval_apart_on_the_fake_clock(token):
+    client, _, ft = build(min_interval=2.5)
+    send(client, "POST")
+    assert ft.sleeps == []  # the first write does not wait
+    send(client, "PUT")
+    assert ft.sleeps == [2.5]
+    ft.mono += 10  # the next write comes later than the interval
+    send(client, "PUT")
+    assert ft.sleeps == [2.5]
+
+
+def test_reads_are_not_paced(token):
+    client, _, ft = build()
+    for _ in range(3):
+        send(client, "GET")
+    assert ft.sleeps == []
+
+
+def test_a_write_that_took_part_of_the_interval_waits_only_the_rest(token):
+    client, _, ft = build(min_interval=2.0)
+    send(client, "POST")
+    ft.mono += 0.5
+    send(client, "PUT")
+    assert ft.sleeps == [1.5]
+
+
+# --- static: the token's variable name lives in one file of the skill ------------------------
+
+
+def files_naming(variable, root):
+    """Relative paths of the files under ``root`` that contain ``variable`` (not caches)."""
+    found = []
+    for path in sorted(root.rglob("*")):
+        if not path.is_file() or "__pycache__" in path.parts or path.suffix == ".pyc":
+            continue
+        if variable.encode() in path.read_bytes():
+            found.append(path.relative_to(root).as_posix())
+    return found
+
+
+def test_the_variable_name_appears_in_no_skill_file_but_clickup_api():
+    assert files_naming("CLICKUP_API_TOKEN", SKILL) == ["scripts/lib/clickup_api.py"]
+
+
+def test_the_scan_finds_a_second_file_that_names_the_variable(tmp_path):
+    copy = tmp_path / "skill"
+    shutil.copytree(SKILL, copy, ignore=shutil.ignore_patterns("__pycache__"))
+    assert files_naming("CLICKUP_API_TOKEN", copy) == ["scripts/lib/clickup_api.py"]
+    (copy / "data" / "extra.json").write_text('{"x": "CLICKUP_API_TOKEN"}')
+    assert files_naming("CLICKUP_API_TOKEN", copy) == [
+        "data/extra.json",
+        "scripts/lib/clickup_api.py",
+    ]

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py
index 9be82d25a..d99b0409c 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py
@@ -156,6 +156,9 @@ class Client:
                 TimeoutError,
                 OSError,
                 http.client.HTTPException,
+                # http.client refuses a header value it cannot send (an inner newline in the
+                # token) with a ValueError whose text holds that value: never let it out
+                ValueError,
             ):
                 raise ClickUpError("unknown" if write else "network") from None
             self._note_rate_limit(headers)
diff --git a/tests/skills/iteration_clickup/test_clickup_api.py b/tests/skills/iteration_clickup/test_clickup_api.py
index be485d930..63ef56f72 100644
--- a/tests/skills/iteration_clickup/test_clickup_api.py
+++ b/tests/skills/iteration_clickup/test_clickup_api.py
@@ -209,6 +209,42 @@ def test_the_sentinel_token_reaches_no_output(token, capsys):
     assert TOKEN not in json.dumps(fake.requests)
 
 
+class RefusingTransport:
+    """A transport that, like http.client, refuses a header value with a ValueError whose
+    text holds that value."""
+
+    def __call__(self, req, timeout=None):
+        raise ValueError(f"Invalid header value {req.get_header('Authorization')!r}")
+
+
+@pytest.mark.parametrize("kind, reason", [("GET", "network"), ("POST", "unknown")])
+def test_a_value_error_holding_the_header_is_wrapped_without_the_token(
+    token, kind, reason
+):
+    client, _, _ = build(RefusingTransport())
+    error = reason_of(client, kind)
+    assert error.reason == reason
+    assert TOKEN not in str(error) and TOKEN not in repr(error)
+    assert error.__cause__ is None and error.__suppress_context__ is True
+    # the passing case beside it: the same call on a transport that answers
+    fake_client, _, _ = build()
+    assert send(fake_client, kind)
+
+
+def test_a_token_with_an_inner_newline_never_escapes_on_the_real_transport(monkeypatch):
+    # http.client refuses the header before any connection is opened (and the guard of this
+    # folder would refuse a connection anyway)
+    secret = "sentinel-first-line\nsentinel-second-line"
+    monkeypatch.setenv("CLICKUP_API_TOKEN", secret)
+    client = api.Client()
+    with pytest.raises(api.ClickUpError) as caught:
+        client.request("GET", "/user")
+    assert caught.value.reason == "network"
+    for part in secret.split("\n"):
+        assert part not in str(caught.value) and part not in repr(caught.value)
+    assert caught.value.__cause__ is None and caught.value.__suppress_context__
+
+
 # --- the closed method set and the time-entry refusal ---------------------------------------
 
 

Earlier blocking findings of this start (empty on the first review): F1.2 sev=blocking trigger=B3 ac=T4.AC3 at=src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:148 anchor=src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:148 chk=n,n,y,n family=token-exposure fix=add ValueError to the transport except so it raises ClickUpError(unknown for a write, network for a read) from None, and add a test with a header value that http.client refuses first=A1 origin=new: the transport call is inside a try that does not catch ValueError; a token variable holding an inner newline makes http.client.putheader raise ValueError with the header value in its text, which escapes unwrapped, so an exception can carry the token against the module's own claim.

Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:21:or the token (every raise is ``from None``).
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:79:    except AttributeError:
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:93:        self._transport = transport
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:120:            raise ValueError(f"method {method!r} is not allowed")
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:124:            raise ValueError("a time-entry path is not allowed")
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:126:            raise ClickUpError("not_allowed")
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:128:            raise ClickUpError("not_allowed")
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:131:            raise ClickUpError("not_allowed")
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:134:            raise ClickUpError("auth")
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:148:                with self._transport(req, timeout=TIMEOUT_SECONDS) as resp:
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:151:            except urllib.error.HTTPError as exc:
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:154:            except (
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:163:                raise ClickUpError("unknown" if write else "network") from None
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:169:            except (UnicodeDecodeError, ValueError):
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:170:                raise ClickUpError("unknown" if write else "bad_response") from None
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:171:        raise ClickUpError("rate_limited")  # pragma: no cover
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:179:        except Exception:  # noqa: BLE001  (closing a body must never hide the answer)
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:183:            raise ClickUpError("auth") from None
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:187:                raise ClickUpError("rate_limited", retry_at) from None
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:191:            raise ClickUpError("unknown" if write else f"http_{code}") from None
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:192:        raise ClickUpError(f"http_{code}") from None
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:202:        except (TypeError, ValueError):
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:205:            except (TypeError, ValueError):
src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:221:            raise ClickUpError("rate_limited", self._resume_at) from None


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
