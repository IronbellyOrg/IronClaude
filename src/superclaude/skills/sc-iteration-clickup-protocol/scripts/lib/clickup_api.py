"""The one shared helper for ClickUp calls (standard library only).

Every HTTP request to ClickUp goes through ``Client.request``, and this is the only file that reads the
token's environment variable. Rules:

1. A closed method set: ``GET``, ``POST`` and ``PUT``. Any other method, and any path with a time-entry
   segment, raises ``ValueError`` before the transport is called, so nothing is deleted and logged time
   survives by construction.
2. A call that matches none of ``ROUTES`` raises ``ClickUpError("not_allowed")`` before the transport is called.
3. No write is ever retried; a write whose answer may have been lost raises ``unknown``.
4. A 429 is retried only on a ``GET``: wait once, retry once, then ``rate_limited``.
5. Two writes are at least ``min_interval`` apart.
6. The transport is passed in (the signature of ``urllib.request.urlopen(req, timeout)``), so a test passes a fake.

The reason words of a ``ClickUpError`` are ``auth``, ``rate_limited``, ``http_<code>``, ``network``,
``bad_response``, ``unknown``, ``not_found``, ``inaccessible``, ``not_allowed`` and ``page_cap``. No exception
carries a header, a body or the token (every raise is ``from None``).
"""

import http.client
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.clickup.com/api/v2"
TIMEOUT_SECONDS = 30
METHODS = frozenset({"GET", "POST", "PUT"})
MAX_WAIT_SECONDS = 60
COMMENT_PAGE_SIZE = 25
TOKEN_VARIABLE = "CLICKUP_API_TOKEN"

# The only calls the skill makes: reads of the list, the task listing, a task and its comments, and the three
# writes (create a task, update a task, post a comment).
ROUTES = (
    ("GET", "/user"),
    ("GET", "/team"),
    ("GET", "/list/{}"),
    ("GET", "/team/{}/task"),
    ("GET", "/task/{}"),
    ("GET", "/task/{}/comment"),
    ("POST", "/list/{}/task"),
    ("PUT", "/task/{}"),
    ("POST", "/task/{}/comment"),
)
_TIME_SEGMENTS = frozenset({"time", "time_entries", "time_in_status"})
_CLOSED_TYPES = ("closed", "done")


class ClickUpError(Exception):
    """A failure reported by a closed reason word; ``retry_at`` is an epoch time or None."""

    def __init__(self, reason, retry_at=None):
        super().__init__(reason)
        self.reason = reason
        self.retry_at = retry_at


def token_present():
    """True when the token variable is set and not empty; never returns the value."""
    return bool((os.environ.get(TOKEN_VARIABLE) or "").strip())


def holds_token(text):
    """True when ``text`` holds the token's value (checked before a file is written); never returns it."""
    token = (os.environ.get(TOKEN_VARIABLE) or "").strip()
    return bool(token) and token in text


def _allowed(method, route):
    parts = route.strip("/").split("/")
    for verb, template in ROUTES:
        wanted = template.strip("/").split("/")
        if verb == method and len(wanted) == len(parts):
            if all(w == "{}" and g or w == g for w, g in zip(wanted, parts)):
                return True
    return False


def _quote(value):
    return urllib.parse.quote(str(value), safe="")


def _mark_closed(task):
    """Set ``closed`` on a task and its listed subtasks: a ``done`` or ``closed`` status type, or a date_closed."""
    if isinstance(task, dict):
        status = task.get("status")
        kind = status.get("type") if isinstance(status, dict) else None
        task["closed"] = bool(kind in _CLOSED_TYPES or task.get("date_closed"))
        for sub in task.get("subtasks") or []:
            _mark_closed(sub)
    return task


def _as_dict(body):
    if not isinstance(body, dict):
        raise ClickUpError("bad_response") from None
    return body


def _header(headers, name):
    try:
        return headers.get(name)
    except AttributeError:
        return None


class Client:
    def __init__(
        self,
        transport=urllib.request.urlopen,
        sleep=time.sleep,
        clock=time.monotonic,
        now=time.time,
        min_interval=1.0,
    ):
        self._transport = transport
        self._sleep = sleep
        self._clock = clock
        self._now = now
        self._min_interval = min_interval
        self._last_write = None
        self._resume_at = None  # epoch time before which no request is sent

    # --- one request ---------------------------------------------------------

    def request(self, method, path, body=None):
        """Send one request; return the decoded JSON body (``{}`` for an empty one)."""
        if method not in METHODS:
            raise ValueError(f"method {method!r} is not allowed")
        route = path.partition("?")[0]
        segments = route.split("/")
        if _TIME_SEGMENTS & {s.lower() for s in segments}:
            raise ValueError("a time-entry path is not allowed")
        if not route.startswith("/") or any(s in ("", ".", "..") for s in segments[1:]):
            raise ClickUpError("not_allowed")
        if not _allowed(method, route):
            raise ClickUpError("not_allowed")
        write = method != "GET"
        token = (os.environ.get(TOKEN_VARIABLE) or "").strip()
        if not token:
            raise ClickUpError("auth")

        self._honor_pause()
        if write:
            self._pace()
        data = None if body is None else json.dumps(body).encode("utf-8")
        attempts = 1 if write else 2
        for attempt in range(attempts):
            req = urllib.request.Request(API + path, data=data, method=method)
            req.add_header("Authorization", token)
            req.add_header("Accept", "application/json")
            if data is not None:
                req.add_header("Content-Type", "application/json")
            try:
                with self._transport(req, timeout=TIMEOUT_SECONDS) as resp:
                    raw = resp.read()
                    headers = getattr(resp, "headers", None)
            except urllib.error.HTTPError as exc:
                self._on_http_error(method, exc, attempt, attempts)
                continue  # a GET 429 that waited: retry once
            except (
                urllib.error.URLError,
                TimeoutError,
                OSError,
                http.client.HTTPException,
                # http.client refuses a header value it cannot send (an inner newline in the token) with a
                # ValueError whose text holds that value: never let it out
                ValueError,
            ):
                raise ClickUpError("unknown" if write else "network") from None
            self._note_rate_limit(headers)
            if not raw:
                return {}
            try:
                return json.loads(raw.decode("utf-8"))
            except (UnicodeDecodeError, ValueError):
                raise ClickUpError("unknown" if write else "bad_response") from None
        raise ClickUpError("rate_limited")  # pragma: no cover

    def _on_http_error(self, method, exc, attempt, attempts):
        """Raise the reason word for an HTTP error, or return after a GET 429 waited."""
        code = exc.code
        headers = exc.headers
        try:
            exc.close()
        except Exception:  # noqa: BLE001  (closing a body must never hide the answer)
            pass
        write = method != "GET"
        if code in (401, 403):
            raise ClickUpError("auth") from None
        if code == 429:
            delay, retry_at = self._delay(headers)
            if write or attempt + 1 >= attempts or delay > MAX_WAIT_SECONDS:
                raise ClickUpError("rate_limited", retry_at) from None
            self._sleep(delay)
            return
        if code >= 500:
            raise ClickUpError("unknown" if write else f"http_{code}") from None
        raise ClickUpError(f"http_{code}") from None

    # --- rate limit and pacing -------------------------------------------------

    def _delay(self, headers):
        """``(seconds to wait, epoch time to retry at)`` from the answer's headers."""
        now = self._now()
        try:
            delay = max(0.0, float(_header(headers, "X-RateLimit-Reset")) + 1 - now)
        except (TypeError, ValueError):
            try:
                delay = max(0.0, float(_header(headers, "Retry-After")))
            except (TypeError, ValueError):
                delay = 1.0
        return delay, now + delay

    def _note_rate_limit(self, headers):
        """After an answer with ``X-RateLimit-Remaining`` 0, the next request waits."""
        if str(_header(headers, "X-RateLimit-Remaining")) == "0":
            self._resume_at = self._delay(headers)[1]

    def _honor_pause(self):
        if self._resume_at is None:
            return
        remaining = self._resume_at - self._now()
        if remaining <= 0:
            self._resume_at = None
        elif remaining > MAX_WAIT_SECONDS:
            raise ClickUpError("rate_limited", self._resume_at) from None
        else:
            self._sleep(remaining)
            self._resume_at = None

    def _pace(self):
        if self._last_write is not None:
            wait = self._min_interval - (self._clock() - self._last_write)
            if wait > 0:
                self._sleep(wait)
        self._last_write = self._clock()

    # --- the calls the verbs use -------------------------------------------------

    def get_list(self, list_id):
        return _as_dict(self.request("GET", f"/list/{_quote(list_id)}"))

    def list_tasks(self, workspace_id, list_ids, max_pages):
        """Page from 0 with subtasks, markdown descriptions and closed tasks. Complete after a page whose
        ``last_page`` is true or, for a page with no flag, after an empty page. Returns ``(tasks, complete)``;
        reaching ``max_pages`` first gives ``complete`` False."""
        tasks = []
        for page in range(max_pages):
            query = [
                ("page", page),
                ("subtasks", "true"),
                ("include_markdown_description", "true"),
                ("include_closed", "true"),
            ] + [("list_ids[]", list_id) for list_id in list_ids]
            path = f"/team/{_quote(workspace_id)}/task?{urllib.parse.urlencode(query)}"
            body = _as_dict(self.request("GET", path))
            got = body.get("tasks") or []
            tasks.extend(_mark_closed(task) for task in got)
            if "last_page" in body:
                if body["last_page"] is True:
                    return tasks, True
            elif not got:
                return tasks, True
        return tasks, False

    def get_task(self, task_id):
        try:
            return _mark_closed(
                _as_dict(self.request("GET", f"/task/{_quote(task_id)}"))
            )
        except ClickUpError as exc:
            if exc.reason == "auth":
                # the token may work and this one task be hidden from it
                try:
                    self.request("GET", "/user")
                except ClickUpError:
                    raise ClickUpError("auth") from None
                raise ClickUpError("inaccessible") from None
            if exc.reason == "http_404":
                raise ClickUpError("not_found") from None
            raise

    def create_task(self, list_id, body):
        return _as_dict(self.request("POST", f"/list/{_quote(list_id)}/task", body))

    def update_task(self, task_id, body):
        return _as_dict(self.request("PUT", f"/task/{_quote(task_id)}", body))

    def get_comments(self, task_id, max_pages=20):
        """Every comment of a task, newest first, 25 per page, paged back with ``start`` and ``start_id`` taken
        from the last comment of a page. Reaching ``max_pages`` first raises ``page_cap``."""
        base = f"/task/{_quote(task_id)}/comment"
        query, kept = "", []
        for _ in range(max_pages):
            page = _as_dict(self.request("GET", base + query)).get("comments") or []
            kept.extend(page)
            if len(page) < COMMENT_PAGE_SIZE:
                return kept
            try:
                query = "?" + urllib.parse.urlencode(
                    {"start": page[-1]["date"], "start_id": page[-1]["id"]}
                )
            except (KeyError, TypeError):
                raise ClickUpError("bad_response") from None
        raise ClickUpError("page_cap")

    def post_comment(self, task_id, text):
        return _as_dict(
            self.request(
                "POST", f"/task/{_quote(task_id)}/comment", {"comment_text": text}
            )
        )
