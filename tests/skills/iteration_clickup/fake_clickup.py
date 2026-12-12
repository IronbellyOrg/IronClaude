"""A fake ClickUp transport with the signature of ``urllib.request.urlopen(req, timeout)``.

Not a test module. Built like ``FakeClickUp`` in ``tests/skills/test_clickup_claim.py``
(lines 101 to 157): it serves recorded response shapes by method and path, consumes forced
answers in order, raises ``urllib.error.HTTPError`` with an ``X-RateLimit-Reset`` or
``Retry-After`` header for a 429, can set ``X-RateLimit-Remaining`` on answers, can raise
``TimeoutError`` or serve an unreadable body, and records every request (method, path,
query, body, and whether an ``Authorization`` header was present, never its value).

Routes: ``FakeClickUp(routes={("GET", "/user"): <answer>, ...})`` where the path has no
query string and no ``/api/v2`` prefix, and an answer is one of

- a ``dict`` or ``list`` (the JSON body, served every time),
- a ``str`` (the name of a file under ``fixtures/recorded/``, e.g. ``"user.json"``),
- a ``Response`` (body, status, headers),
- a ``list`` of the above wrapped as ``Sequence([...])`` (served in order, the last one
  repeating),
- a callable ``f(request: dict) -> answer`` (for paging: it reads ``request["query"]``).

A path segment in a route written as ``{name}`` matches any one segment.
"""

import email.message
import io
import json
import urllib.error
import urllib.parse
from pathlib import Path

RECORDED = Path(__file__).resolve().parent / "fixtures" / "recorded"
PREFIX = "/api/v2"

DEFAULT_ROUTES = {
    ("GET", "/user"): "user.json",
    ("GET", "/team"): "team.json",
}


class Response:
    """One answer: a body (dict, list, bytes or str), a status and extra headers."""

    def __init__(self, body=None, status=200, headers=None):
        self.body = {} if body is None else body
        self.status = status
        self.headers = dict(headers or {})


class Sequence:
    """Answers served one per request, in order; the last one repeats."""

    def __init__(self, answers):
        self.answers = list(answers)


class Forced:
    """A forced answer consumed before routing: an HTTP error status, or a failure kind."""

    def __init__(self, kind, status=None, headers=None):
        self.kind = kind  # "http", "timeout", "urlerror", "bad_body", "pass"
        self.status = status
        self.headers = dict(headers or {})


def http(status, **headers):
    """A forced HTTP error, e.g. ``http(429, **{"X-RateLimit-Reset": "1000"})``."""
    return Forced("http", status, headers)


TIMEOUT = Forced("timeout")
URLERROR = Forced("urlerror")
BAD_BODY = Forced("bad_body")
PASS = Forced("pass")


def load_fixture(name):
    return json.loads((RECORDED / name).read_text(encoding="utf-8"))


class _Resp(io.BytesIO):
    """What ``urlopen`` returns: readable, a context manager, with ``headers`` and ``status``."""

    def __init__(self, raw, status=200, headers=None):
        super().__init__(raw)
        self.status = status
        self.headers = email.message.Message()
        for key, value in (headers or {}).items():
            self.headers[key] = str(value)


class FakeClickUp:
    def __init__(self, routes=None, forced=None, remaining=None, reset=None):
        self.routes = dict(DEFAULT_ROUTES)
        self.routes.update(routes or {})
        self.forced = list(forced or [])
        self.remaining = (
            remaining  # sets X-RateLimit-Remaining on 2xx answers when not None
        )
        self.reset = reset  # sets X-RateLimit-Reset on 2xx answers when not None
        self.requests = []
        self._served = {}

    # --- recording ---------------------------------------------------------

    def calls(self, method=None):
        return [r for r in self.requests if method is None or r["method"] == method]

    def writes(self):
        return [r for r in self.requests if r["method"] in ("POST", "PUT", "DELETE")]

    def paths(self, method=None):
        return [r["path"] for r in self.calls(method)]

    # --- the transport -----------------------------------------------------

    def __call__(self, req, timeout=None):
        parsed = urllib.parse.urlparse(req.full_url)
        path = (
            parsed.path[len(PREFIX) :]
            if parsed.path.startswith(PREFIX)
            else parsed.path
        )
        body = json.loads(req.data.decode("utf-8")) if req.data else None
        record = {
            "method": req.get_method(),
            "path": path,
            "query": parsed.query,
            "params": urllib.parse.parse_qs(parsed.query),
            "body": body,
            "has_auth": req.get_header("Authorization") is not None,
            "timeout": timeout,
        }
        self.requests.append(record)

        if self.forced:
            forced = self.forced.pop(0)
            if forced.kind == "http":
                raise urllib.error.HTTPError(
                    req.full_url,
                    forced.status,
                    "error",
                    _headers(forced.headers),
                    io.BytesIO(b"{}"),
                )
            if forced.kind == "timeout":
                raise TimeoutError("timed out")
            if forced.kind == "urlerror":
                raise urllib.error.URLError("connection lost")
            if forced.kind == "bad_body":
                return _Resp(b"\xff\xfenot json", 200, self._rate_headers())
            # "pass": fall through to the route

        answer = self._route(record)
        if isinstance(answer, Response):
            if answer.status >= 400:
                raise urllib.error.HTTPError(
                    req.full_url,
                    answer.status,
                    "error",
                    _headers(answer.headers),
                    io.BytesIO(_encode(answer.body)),
                )
            headers = dict(self._rate_headers())
            headers.update(answer.headers)
            return _Resp(_encode(answer.body), answer.status, headers)
        return _Resp(_encode(answer), 200, self._rate_headers())

    def _rate_headers(self):
        headers = {}
        if self.remaining is not None:
            headers["X-RateLimit-Remaining"] = self.remaining
        if self.reset is not None:
            headers["X-RateLimit-Reset"] = self.reset
        return headers

    def _route(self, record):
        key = self._match(record["method"], record["path"])
        if key is None:
            raise AssertionError(
                f"unexpected request {record['method']} {record['path']}"
            )
        answer = self.routes[key]
        if isinstance(answer, Sequence):
            index = self._served.get(key, 0)
            self._served[key] = index + 1
            answer = answer.answers[min(index, len(answer.answers) - 1)]
        if callable(answer):
            answer = answer(record)
        if isinstance(answer, str):
            answer = load_fixture(answer)
        return answer

    def _match(self, method, path):
        if (method, path) in self.routes:
            return (method, path)
        parts = path.strip("/").split("/")
        for route_method, route_path in self.routes:
            if route_method != method:
                continue
            route_parts = route_path.strip("/").split("/")
            if len(route_parts) == len(parts) and all(
                (r.startswith("{") and r.endswith("}") and p) or r == p
                for r, p in zip(route_parts, parts)
            ):
                return (route_method, route_path)
        return None


def _headers(mapping):
    headers = email.message.Message()
    for key, value in mapping.items():
        headers[key] = str(value)
    return headers


def _encode(body):
    if isinstance(body, bytes):
        return body
    if isinstance(body, str):
        return body.encode("utf-8")
    return json.dumps(body).encode("utf-8")
