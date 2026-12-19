"""A fake ClickUp transport with the signature of ``urllib.request.urlopen(req, timeout)``, for the client tests.

Not a test module. It serves answers by method and path, consumes forced failures in order (an HTTP error status with
headers, or a timeout), and records every request (method, path, query, body, and whether an ``Authorization`` header
was present, never its value). The stateful fake of the flow tests is ``world.World``.

Routes: ``FakeClickUp(routes={("GET", "/task/{id}"): <answer>, ...})`` where the path has no query string and no
``/api/v2`` prefix, and an answer is a ``dict`` or ``list`` (the JSON body), a ``Response`` (body, status, headers) or a
callable ``f(request: dict) -> answer`` (for paging: it reads ``request["params"]``). A path segment written ``{name}``
matches any one segment.
"""

import email.message
import io
import json
import urllib.error
import urllib.parse

PREFIX = "/api/v2"


class Response:
    """One answer: a body (dict or list), a status and extra headers."""

    def __init__(self, body=None, status=200, headers=None):
        self.body = {} if body is None else body
        self.status = status
        self.headers = dict(headers or {})


class Forced:
    """A forced failure consumed before routing: an HTTP error status, or a timeout."""

    def __init__(self, kind, status=None, headers=None):
        self.kind, self.status, self.headers = kind, status, dict(headers or {})


def http(status, **headers):
    """A forced HTTP error, e.g. ``http(429, **{"Retry-After": "2"})``."""
    return Forced("http", status, headers)


TIMEOUT = Forced("timeout")


def _headers(mapping):
    headers = email.message.Message()
    for key, value in mapping.items():
        headers[key] = str(value)
    return headers


class _Resp(io.BytesIO):
    """What ``urlopen`` returns: readable, a context manager, with ``headers`` and ``status``."""

    def __init__(self, raw, status=200, headers=None):
        super().__init__(raw)
        self.status, self.headers = status, _headers(headers or {})


class FakeClickUp:
    def __init__(self, routes=None, forced=None):
        self.routes = dict(routes or {})
        self.forced = list(forced or [])
        self.requests = []

    def __call__(self, req, timeout=None):
        parsed = urllib.parse.urlparse(req.full_url)
        path = (
            parsed.path[len(PREFIX) :]
            if parsed.path.startswith(PREFIX)
            else parsed.path
        )
        record = {
            "method": req.get_method(),
            "path": path,
            "params": urllib.parse.parse_qs(parsed.query),
            "body": json.loads(req.data.decode("utf-8")) if req.data else None,
            "has_auth": req.get_header("Authorization") is not None,
        }
        self.requests.append(record)
        if self.forced:
            forced = self.forced.pop(0)
            if forced.kind == "timeout":
                raise TimeoutError("timed out")
            raise urllib.error.HTTPError(
                req.full_url,
                forced.status,
                "error",
                _headers(forced.headers),
                io.BytesIO(b"{}"),
            )
        answer = self.routes[self._match(record["method"], path)]
        if callable(answer):
            answer = answer(record)
        if isinstance(answer, Response):
            if answer.status >= 400:
                raise urllib.error.HTTPError(
                    req.full_url,
                    answer.status,
                    "error",
                    _headers(answer.headers),
                    io.BytesIO(b"{}"),
                )
            return _Resp(
                json.dumps(answer.body).encode("utf-8"), answer.status, answer.headers
            )
        return _Resp(json.dumps(answer).encode("utf-8"))

    def _match(self, method, path):
        parts = path.strip("/").split("/")
        for route_method, route_path in self.routes:
            wanted = route_path.strip("/").split("/")
            if route_method == method and len(wanted) == len(parts):
                if all(
                    (w.startswith("{") and w.endswith("}") and p) or w == p
                    for w, p in zip(wanted, parts)
                ):
                    return (route_method, route_path)
        raise AssertionError(f"unexpected request {method} {path}")
