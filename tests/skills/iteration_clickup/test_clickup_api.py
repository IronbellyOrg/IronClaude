"""``lib/clickup_api.py``: the one shared helper for ClickUp calls (design section 14).

Every case runs on the fake transport and fake ``sleep``, ``clock`` and ``now``: no real
wait and no socket. The token is a made-up sentinel. Each refusal or failure case sits beside
a passing case.
"""

import json
import shutil

import pytest

from .fake_clickup import (
    BAD_BODY,
    TIMEOUT,
    URLERROR,
    FakeClickUp,
    Response,
    http,
)
from .loader import SKILL, load_api

api = load_api()

TOKEN = "sentinel-made-up-token"
NOW = 1_000_000.0  # a made-up epoch time for the injected ``now``


class FakeTime:
    """Fake ``sleep``, ``clock`` and ``now`` that move together and record every sleep."""

    def __init__(self):
        self.epoch = NOW
        self.mono = 100.0
        self.sleeps = []

    def now(self):
        return self.epoch

    def clock(self):
        return self.mono

    def sleep(self, seconds):
        self.sleeps.append(seconds)
        self.epoch += seconds
        self.mono += seconds


ROUTES = {
    ("GET", "/user"): {"user": {"id": 9000001}},
    ("GET", "/task/{task_id}"): {"id": "task0001"},
    ("POST", "/list/{list_id}/task"): {"id": "task0002"},
    ("PUT", "/task/{task_id}"): {"id": "task0001"},
    ("POST", "/task/{task_id}/comment"): {"id": "comm0001"},
}
WRITE_ALLOW = {
    ("POST", "/list/list0001/task"),
    ("PUT", "/task/task0001"),
    ("POST", "/task/task0001/comment"),
}
REQUESTS = {
    "GET": ("GET", "/task/task0001", None),
    "POST": ("POST", "/list/list0001/task", {"name": "Example"}),
    "PUT": ("PUT", "/task/task0001", {"name": "Example"}),
}


@pytest.fixture
def token(monkeypatch):
    monkeypatch.setenv("CLICKUP_API_TOKEN", TOKEN)
    return TOKEN


def build(fake=None, forced=None, **client_kwargs):
    """A client on a fake transport and fake time; ``(client, fake, time)``."""
    fake = fake or FakeClickUp(routes=ROUTES, forced=forced)
    ft = FakeTime()
    client = api.Client(
        transport=fake, sleep=ft.sleep, clock=ft.clock, now=ft.now, **client_kwargs
    )
    client.allow(WRITE_ALLOW)
    return client, fake, ft


def send(client, kind):
    method, path, body = REQUESTS[kind]
    return client.request(method, path, body)


def reason_of(client, kind):
    with pytest.raises(api.ClickUpError) as caught:
        send(client, kind)
    return caught.value


# --- the module's small public surface --------------------------------------------------


def test_methods_are_exactly_get_post_put():
    assert api.METHODS == frozenset({"GET", "POST", "PUT"})
    assert api.API == "https://api.clickup.com/api/v2"
    assert api.TIMEOUT_SECONDS == 30


@pytest.mark.parametrize("value, expected", [(TOKEN, True), ("", False), ("  ", False)])
def test_token_present_reads_the_variable_and_never_returns_it(
    monkeypatch, value, expected
):
    monkeypatch.setenv("CLICKUP_API_TOKEN", value)
    result = api.token_present()
    assert result is expected
    assert TOKEN not in repr(result)


def test_token_present_is_false_when_the_variable_is_unset():
    assert api.token_present() is False


def test_env_without_token_is_a_copy_without_the_variable(token, monkeypatch):
    monkeypatch.setenv("SOME_OTHER_VARIABLE", "kept")
    env = api.env_without_token()
    assert "CLICKUP_API_TOKEN" not in env
    assert env["SOME_OTHER_VARIABLE"] == "kept"
    import os

    assert os.environ["CLICKUP_API_TOKEN"] == TOKEN  # the copy left the real one alone
    env["SOME_OTHER_VARIABLE"] = "changed"
    assert os.environ["SOME_OTHER_VARIABLE"] == "kept"


def test_clickup_error_carries_a_reason_and_an_optional_retry_time():
    plain = api.ClickUpError("auth")
    assert (plain.reason, plain.retry_at, str(plain)) == ("auth", None, "auth")
    waiting = api.ClickUpError("rate_limited", retry_at=12.5)
    assert waiting.retry_at == 12.5


# --- headers, the token and what an error may carry ---------------------------------------


class Capture(FakeClickUp):
    """The fake, also keeping each ``urllib`` request so a case can read its headers."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.reqs = []

    def __call__(self, req, timeout=None):
        self.reqs.append(req)
        return super().__call__(req, timeout)


def test_token_goes_only_in_the_authorization_header_with_the_other_headers(token):
    fake = Capture(routes=ROUTES)
    client, _, _ = build(fake)
    send(client, "GET")
    send(client, "POST")
    get, post = fake.reqs
    assert get.get_header("Authorization") == TOKEN
    assert get.get_header("Accept") == "application/json"
    assert get.get_header("Content-type") is None  # no body, no content type
    assert post.get_header("Authorization") == TOKEN
    assert post.get_header("Content-type") == "application/json"
    assert json.loads(post.data) == {"name": "Example"}
    assert [r["timeout"] for r in fake.requests] == [30, 30]
    others = [v for r in fake.reqs for k, v in r.header_items() if k != "Authorization"]
    assert TOKEN not in " ".join(others) and TOKEN not in (get.full_url + post.full_url)


def test_token_is_read_at_the_moment_of_the_request(monkeypatch):
    fake = Capture(routes=ROUTES)
    client, _, _ = build(fake)
    monkeypatch.setenv("CLICKUP_API_TOKEN", "first-sentinel")
    send(client, "GET")
    monkeypatch.setenv("CLICKUP_API_TOKEN", "second-sentinel")
    send(client, "GET")
    assert [r.get_header("Authorization") for r in fake.reqs] == [
        "first-sentinel",
        "second-sentinel",
    ]


def test_no_token_is_auth_and_no_call_is_made(monkeypatch, token):
    client, fake, _ = build()
    assert send(client, "GET") == {"id": "task0001"}  # the passing case beside it
    monkeypatch.delenv("CLICKUP_API_TOKEN")
    error = reason_of(client, "GET")
    assert error.reason == "auth"
    assert len(fake.requests) == 1  # only the first call was made


@pytest.mark.parametrize("kind", ["GET", "POST", "PUT"])
def test_an_error_carries_no_token_header_body_or_traceback_chain(token, kind):
    client, fake, _ = build(forced=[http(500, **{"X-Secret-Header": TOKEN})])
    error = reason_of(client, kind)
    assert TOKEN not in str(error) and TOKEN not in repr(error)
    assert error.__cause__ is None and error.__suppress_context__ is True
    assert TOKEN not in json.dumps(fake.requests)


def test_the_sentinel_token_reaches_no_output(token, capsys):
    client, fake, _ = build(forced=[TIMEOUT, BAD_BODY])
    for _ in range(2):
        with pytest.raises(api.ClickUpError):
            send(client, "GET")
    send(client, "GET")
    out, err = capsys.readouterr()
    assert TOKEN not in out and TOKEN not in err
    assert TOKEN not in json.dumps(fake.requests)


class RefusingTransport:
    """A transport that, like http.client, refuses a header value with a ValueError whose
    text holds that value."""

    def __call__(self, req, timeout=None):
        raise ValueError(f"Invalid header value {req.get_header('Authorization')!r}")


@pytest.mark.parametrize("kind, reason", [("GET", "network"), ("POST", "unknown")])
def test_a_value_error_holding_the_header_is_wrapped_without_the_token(
    token, kind, reason
):
    client, _, _ = build(RefusingTransport())
    error = reason_of(client, kind)
    assert error.reason == reason
    assert TOKEN not in str(error) and TOKEN not in repr(error)
    assert error.__cause__ is None and error.__suppress_context__ is True
    # the passing case beside it: the same call on a transport that answers
    fake_client, _, _ = build()
    assert send(fake_client, kind)


def test_a_token_with_an_inner_newline_never_escapes_on_the_real_transport(monkeypatch):
    # http.client refuses the header before any connection is opened (and the guard of this
    # folder would refuse a connection anyway)
    secret = "sentinel-first-line\nsentinel-second-line"
    monkeypatch.setenv("CLICKUP_API_TOKEN", secret)
    client = api.Client()
    with pytest.raises(api.ClickUpError) as caught:
        client.request("GET", "/user")
    assert caught.value.reason == "network"
    for part in secret.split("\n"):
        assert part not in str(caught.value) and part not in repr(caught.value)
    assert caught.value.__cause__ is None and caught.value.__suppress_context__


# --- the closed method set and the time-entry refusal ---------------------------------------


@pytest.mark.parametrize("method", ["DELETE", "PATCH", "HEAD", "get"])
def test_a_method_outside_the_set_raises_before_the_transport(token, method):
    client, fake, _ = build()
    assert send(client, "GET")  # the passing case: a method inside the set goes out
    with pytest.raises(ValueError):
        client.request(method, "/task/task0001")
    assert len(fake.requests) == 1


@pytest.mark.parametrize(
    "path",
    [
        "/task/task0001/time",
        "/team/team0001/time_entries",
        "/task/task0001/time_in_status",
        "/team/team0001/time_entries/current",
        "/task/task0001/Time",
    ],
)
def test_a_time_entry_path_raises_before_the_transport(token, path):
    client, fake, _ = build()
    assert client.request("GET", "/task/task0001")  # the passing case
    with pytest.raises(ValueError):
        client.request("GET", path)
    assert len(fake.requests) == 1


# --- a call with no row, and the allow-list of writes ---------------------------------------


@pytest.mark.parametrize(
    "method, path",
    [
        ("GET", "/folder/folder0001"),
        ("GET", "/user/extra"),
        ("GET", "/user/"),
        ("GET", "user"),
        ("GET", "/task/../team"),
        ("GET", "/task/./task0001"),
        ("GET", "/task//comment"),
        ("POST", "/user"),
        ("PUT", "/list/list0001"),
        ("POST", "/team/team0001/task"),
    ],
)
def test_a_call_that_matches_no_row_is_not_allowed_before_the_transport(
    token, method, path
):
    client, fake, _ = build()
    assert send(client, "GET")  # the passing case: a call with a row goes out
    client.allow({(method, path)})  # even an allowed write needs a row
    with pytest.raises(api.ClickUpError) as caught:
        client.request(method, path, {} if method != "GET" else None)
    assert caught.value.reason == "not_allowed"
    assert len(fake.requests) == 1


def test_an_injected_surface_replaces_the_file(token):
    rows = [{"method": "GET", "path": "/thing/{id}"}]
    fake = FakeClickUp(routes={("GET", "/thing/{id}"): {"ok": True}})
    client = api.Client(transport=fake, surface=rows)
    assert client.request("GET", "/thing/abc") == {"ok": True}
    with pytest.raises(api.ClickUpError) as caught:
        client.request(
            "GET", "/user"
        )  # a row of the real file, absent from this surface
    assert caught.value.reason == "not_allowed"


def test_a_segment_template_matches_one_non_empty_segment_only(token):
    client, fake, _ = build()
    assert client.request("GET", "/task/task0001")
    for path in ("/task", "/task/a/b"):
        with pytest.raises(api.ClickUpError) as caught:
            client.request("GET", path)
        assert caught.value.reason == "not_allowed"


@pytest.mark.parametrize("kind", ["POST", "PUT"])
def test_a_write_outside_the_allow_list_is_not_allowed_before_the_transport(
    token, kind
):
    client, fake, _ = build()
    assert send(client, kind)  # the passing case: the exact entry is allowed
    method, path, body = REQUESTS[kind]
    client.allow(set())
    with pytest.raises(api.ClickUpError) as caught:
        client.request(method, path, body)
    assert caught.value.reason == "not_allowed"
    client.allow(
        {(method, path.replace("0001", "0009"))}
    )  # another id is another entry
    with pytest.raises(api.ClickUpError):
        client.request(method, path, body)
    assert len(fake.requests) == 1


def test_the_allow_list_compares_the_path_without_its_query(token):
    client, fake, _ = build()
    assert client.request("PUT", "/task/task0001?custom_task_ids=false", {"a": 1})
    assert fake.requests[0]["query"] == "custom_task_ids=false"


def test_allow_replaces_the_set_it_does_not_add_to(token):
    client, fake, _ = build()
    client.allow({("PUT", "/task/task0001")})
    with pytest.raises(api.ClickUpError):
        client.request("POST", "/list/list0001/task", {})
    assert not fake.requests


# --- the answer table -------------------------------------------------------------------------


@pytest.mark.parametrize("kind", ["GET", "POST", "PUT"])
def test_a_2xx_answer_gives_the_body_and_an_empty_one_gives_an_empty_dict(token, kind):
    method, path, _ = REQUESTS[kind]
    client, _, _ = build()
    assert send(client, kind)  # a JSON body comes back
    fake = FakeClickUp(routes={(method, path): Response(b"")})
    client, _, _ = build(fake)
    assert send(client, kind) == {}


@pytest.mark.parametrize(
    "status, get, write",
    [
        (401, "auth", "auth"),
        (403, "auth", "auth"),
        (404, "http_404", "http_404"),
        (400, "http_400", "http_400"),
        (418, "http_418", "http_418"),
        (500, "http_500", "unknown"),
        (503, "http_503", "unknown"),
    ],
)
@pytest.mark.parametrize("kind", ["GET", "POST", "PUT"])
def test_an_http_error_status_gives_the_table_reason(token, kind, status, get, write):
    client, fake, _ = build(forced=[http(status)])
    expected = get if kind == "GET" else write
    assert reason_of(client, kind).reason == expected
    assert len(fake.requests) == 1  # no retry, a GET included
    assert send(client, kind)  # the passing case: the same call, served, succeeds


@pytest.mark.parametrize("kind", ["GET", "POST", "PUT"])
def test_a_timeout_connection_loss_or_unreadable_body(token, kind):
    get = {"timeout": "network", "lost": "network", "body": "bad_response"}
    write = {"timeout": "unknown", "lost": "unknown", "body": "unknown"}
    forced = {"timeout": TIMEOUT, "lost": URLERROR, "body": BAD_BODY}
    for name, item in forced.items():
        client, fake, _ = build(forced=[item])
        expected = get[name] if kind == "GET" else write[name]
        assert reason_of(client, kind).reason == expected, name
        assert len(fake.requests) == 1
        assert send(client, kind)  # the passing case beside it


@pytest.mark.parametrize("item", [TIMEOUT, URLERROR, BAD_BODY, http(500)])
@pytest.mark.parametrize("kind", ["POST", "PUT"])
def test_a_write_that_may_have_been_applied_is_never_resent(token, kind, item):
    # RC2: a resent POST would create a duplicate task
    client, fake, ft = build(forced=[item])
    assert reason_of(client, kind).reason == "unknown"
    assert len(fake.writes()) == 1
    assert ft.sleeps == []


# --- rate limits ----------------------------------------------------------------------------


def test_a_get_429_then_success_makes_two_calls(token):
    client, fake, ft = build(forced=[http(429, **{"Retry-After": "3"})])
    assert send(client, "GET") == {"id": "task0001"}
    assert len(fake.calls("GET")) == 2
    assert ft.sleeps == [3.0]


def test_two_get_429s_give_rate_limited(token):
    client, fake, _ = build(forced=[http(429), http(429)])
    error = reason_of(client, "GET")
    assert error.reason == "rate_limited"
    assert len(fake.requests) == 2


def test_a_get_429_waits_until_the_reset_time_plus_one_second_on_the_fake_now(token):
    client, fake, ft = build(
        forced=[http(429, **{"X-RateLimit-Reset": str(int(NOW) + 5)})]
    )
    send(client, "GET")
    assert ft.sleeps == [6.0]


def test_a_get_429_uses_retry_after_when_the_reset_header_is_unreadable(token):
    client, _, ft = build(
        forced=[http(429, **{"X-RateLimit-Reset": "soon", "Retry-After": "4"})]
    )
    send(client, "GET")
    assert ft.sleeps == [4.0]


def test_a_get_429_with_no_headers_waits_one_second(token):
    client, _, ft = build(forced=[http(429)])
    send(client, "GET")
    assert ft.sleeps == [1.0]


def test_a_wait_over_60_seconds_is_not_slept_and_sets_retry_at(token):
    client, fake, ft = build(
        forced=[http(429, **{"X-RateLimit-Reset": str(int(NOW) + 100)})]
    )
    error = reason_of(client, "GET")
    assert error.reason == "rate_limited"
    assert error.retry_at == NOW + 101
    assert ft.sleeps == [] and len(fake.requests) == 1


def test_a_wait_of_exactly_60_seconds_is_slept(token):
    client, _, ft = build(
        forced=[http(429, **{"X-RateLimit-Reset": str(int(NOW) + 59)})]
    )
    send(client, "GET")
    assert ft.sleeps == [60.0]


@pytest.mark.parametrize("kind", ["POST", "PUT"])
def test_a_429_on_a_post_or_put_makes_one_call_and_is_not_slept(token, kind):
    client, fake, ft = build(forced=[http(429, **{"Retry-After": "3"})])
    error = reason_of(client, kind)
    assert error.reason == "rate_limited"
    assert len(fake.requests) == 1 and ft.sleeps == []


def test_an_answer_with_remaining_zero_makes_the_next_request_wait(token):
    fake = FakeClickUp(routes=ROUTES, remaining="0", reset=str(int(NOW) + 10))
    client, _, ft = build(fake)
    send(client, "GET")
    assert ft.sleeps == []  # the answer itself came back at once
    send(client, "GET")
    assert ft.sleeps == [11.0]
    send(client, "GET")
    # the answer still says remaining 0 with the same reset time, which has now passed:
    # nothing more to wait for
    assert ft.sleeps == [11.0]


def test_an_answer_with_remaining_above_zero_makes_no_wait(token):
    fake = FakeClickUp(routes=ROUTES, remaining="5", reset=str(int(NOW) + 10))
    client, _, ft = build(fake)
    send(client, "GET")
    send(client, "GET")
    assert ft.sleeps == []


def test_a_remaining_zero_wait_over_60_seconds_is_not_slept(token):
    fake = FakeClickUp(routes=ROUTES, remaining="0", reset=str(int(NOW) + 100))
    client, _, ft = build(fake)
    send(client, "GET")
    with pytest.raises(api.ClickUpError) as caught:
        send(client, "GET")
    assert caught.value.reason == "rate_limited"
    assert caught.value.retry_at == NOW + 101
    assert ft.sleeps == [] and len(fake.requests) == 1  # the second call never left


def test_a_remaining_zero_wait_that_has_already_passed_is_not_slept(token):
    fake = FakeClickUp(routes=ROUTES, remaining="0", reset=str(int(NOW) + 10))
    client, _, ft = build(fake)
    send(client, "GET")
    ft.epoch += 30  # time passes by itself
    send(client, "GET")
    assert ft.sleeps == []


# --- pacing -----------------------------------------------------------------------------------


def test_two_writes_are_at_least_min_interval_apart_on_the_fake_clock(token):
    client, _, ft = build(min_interval=2.5)
    send(client, "POST")
    assert ft.sleeps == []  # the first write does not wait
    send(client, "PUT")
    assert ft.sleeps == [2.5]
    ft.mono += 10  # the next write comes later than the interval
    send(client, "PUT")
    assert ft.sleeps == [2.5]


def test_reads_are_not_paced(token):
    client, _, ft = build()
    for _ in range(3):
        send(client, "GET")
    assert ft.sleeps == []


def test_a_write_that_took_part_of_the_interval_waits_only_the_rest(token):
    client, _, ft = build(min_interval=2.0)
    send(client, "POST")
    ft.mono += 0.5
    send(client, "PUT")
    assert ft.sleeps == [1.5]


# --- static: the token's variable name lives in one file of the skill ------------------------


def files_naming(variable, root):
    """Relative paths of the files under ``root`` that contain ``variable`` (not caches)."""
    found = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts or path.suffix == ".pyc":
            continue
        if variable.encode() in path.read_bytes():
            found.append(path.relative_to(root).as_posix())
    return found


def test_the_variable_name_appears_in_no_skill_file_but_clickup_api():
    assert files_naming("CLICKUP_API_TOKEN", SKILL) == ["scripts/lib/clickup_api.py"]


def test_the_scan_finds_a_second_file_that_names_the_variable(tmp_path):
    copy = tmp_path / "skill"
    shutil.copytree(SKILL, copy, ignore=shutil.ignore_patterns("__pycache__"))
    assert files_naming("CLICKUP_API_TOKEN", copy) == ["scripts/lib/clickup_api.py"]
    (copy / "data" / "extra.json").write_text('{"x": "CLICKUP_API_TOKEN"}')
    assert files_naming("CLICKUP_API_TOKEN", copy) == [
        "data/extra.json",
        "scripts/lib/clickup_api.py",
    ]


# === the one method per call (Task 5) ===========================================================


from .fake_clickup import load_fixture  # noqa: E402

WORKSPACE = "team0001"


def comment_dates():
    page = load_fixture("comments-page-25.json")["comments"]
    return [int(c["date"]) for c in page]


def comments_route(pages_by_start):
    """A route answering the comment listing: the first call gets the first page, a call
    with ``start`` gets the page keyed by that start value."""

    def answer(request):
        start = request["params"].get("start", [None])[0]
        return load_fixture(pages_by_start[start])

    return answer


COMMENT_PAGES = {
    None: "comments-page-25.json",
    str(comment_dates()[-1]): "comments-page-short.json",
}


def without_flag(name):
    body = dict(load_fixture(name))
    body.pop("last_page", None)
    return body


def tasks_route(*pages):
    def answer(request):
        index = int(request["params"]["page"][0])
        return pages[index] if index < len(pages) else {"tasks": []}

    return answer


def listing(fake_pages, **kwargs):
    fake = FakeClickUp(
        routes={("GET", "/team/{team_id}/task"): tasks_route(*fake_pages)}
    )
    client, fake, ft = build(fake)
    return client, fake


# --- get_user, get_members, get_list ---------------------------------------------------------


def test_get_user_returns_the_token_user(token):
    client, fake, _ = build(
        FakeClickUp()
    )  # its default routes serve the recorded fixtures
    assert client.get_user() == load_fixture("user.json")
    assert fake.paths() == ["/user"]


def test_get_members_returns_the_members_of_the_configured_workspace_only(token):
    client, _, _ = build()
    assert client.get_members("team0001") == [9000001, 9000002]
    assert client.get_members("team0002") == [9000003]  # the passing case beside it
    assert client.get_members("team9999") == []


def test_get_list_reads_the_list_with_its_id_quoted(token):
    fake = FakeClickUp(routes={("GET", "/list/{list_id}"): "list.json"})
    client, fake, _ = build(fake)
    assert client.get_list("list0001")["statuses"][0]["status"] == "to do"
    assert client.get_list("a/b")  # an id is one path segment, whatever it holds
    assert fake.paths() == ["/list/list0001", "/list/a%2Fb"]


# --- list_tasks ------------------------------------------------------------------------------


def test_list_tasks_is_complete_on_a_page_with_last_page_true(token):
    client, fake = listing(
        [load_fixture("tasks-page-flag.json"), load_fixture("tasks-page-last.json")]
    )
    tasks, complete = client.list_tasks(
        WORKSPACE, ["list0001", "list0002"], max_pages=5
    )
    assert complete is True
    assert [t["id"] for t in tasks] == ["task0001", "task0002", "task0003"]
    assert [r["params"]["page"] for r in fake.calls("GET")] == [
        ["0"],
        ["1"],
    ]  # stopped at the flag
    first = fake.calls("GET")[0]["params"]
    assert first["subtasks"] == ["true"]
    assert first["include_markdown_description"] == ["true"]
    assert first["include_closed"] == ["true"]
    assert first["list_ids[]"] == ["list0001", "list0002"]


def test_a_page_without_the_flag_ends_the_listing_only_when_it_is_empty(token):
    full = without_flag("tasks-page-flag.json")  # two tasks, no flag
    client, fake = listing([full])
    tasks, complete = client.list_tasks(WORKSPACE, ["list0001"], max_pages=5)
    assert complete is True and len(tasks) == 2
    assert len(fake.calls("GET")) == 2  # a short page without the flag was not the end


def test_a_short_page_with_no_flag_is_not_taken_as_the_end(token):
    short = {"tasks": [{"id": "task0001", "status": {"type": "open"}}]}
    more = {"tasks": [{"id": "task0002", "status": {"type": "open"}}]}
    client, fake = listing([short, more])
    tasks, complete = client.list_tasks(WORKSPACE, [], max_pages=5)
    assert [t["id"] for t in tasks] == ["task0001", "task0002"]
    assert complete is True
    assert len(fake.calls("GET")) == 3  # page 0, page 1, then the empty page 2


def test_reaching_max_pages_without_an_end_is_not_complete(token):
    page = dict(load_fixture("tasks-page-flag.json"))  # last_page false every time
    client, fake = listing([page, page, page])
    tasks, complete = client.list_tasks(WORKSPACE, ["list0001"], max_pages=2)
    assert complete is False and len(tasks) == 4
    assert len(fake.calls("GET")) == 2
    # the passing case beside it: the flag on the first page ends it at once
    client, fake = listing([load_fixture("tasks-page-last.json")])
    assert client.list_tasks(WORKSPACE, [], max_pages=2)[1] is True
    assert len(fake.calls("GET")) == 1


def test_a_flag_that_is_false_on_an_empty_page_keeps_paging_to_the_cap(token):
    client, fake = listing([{"tasks": [], "last_page": False}] * 3)
    tasks, complete = client.list_tasks(WORKSPACE, [], max_pages=3)
    assert (tasks, complete) == ([], False)
    assert len(fake.calls("GET")) == 3


def test_max_pages_of_zero_makes_no_request_and_is_not_complete(token):
    client, fake = listing([load_fixture("tasks-page-last.json")])
    assert client.list_tasks(WORKSPACE, [], max_pages=0) == ([], False)
    assert fake.requests == []


@pytest.mark.parametrize(
    "task, closed",
    [
        ({"status": {"type": "done"}}, True),
        ({"status": {"type": "closed"}}, True),
        ({"status": {"type": "open"}, "date_closed": "1796000000000"}, True),
        ({"status": {"type": "custom"}, "date_closed": None}, False),
        ({"status": {"type": "open"}}, False),
        ({"status": "to do"}, False),
        ({}, False),
    ],
)
def test_a_task_reads_closed_whichever_listing_returned_it(token, task, closed):
    task = {"id": "task0001", **task}
    client, _ = listing([{"tasks": [dict(task)], "last_page": True}])
    assert client.list_tasks(WORKSPACE, [], 1)[0][0]["closed"] is closed
    fake = FakeClickUp(routes={("GET", "/task/{task_id}"): dict(task)})
    client, _, _ = build(fake)
    assert client.get_task("task0001")["closed"] is closed


def test_the_listed_subtasks_of_a_task_get_closed_too(token):
    fake = FakeClickUp(routes={("GET", "/task/{task_id}"): "task-with-subtasks.json"})
    client, _, _ = build(fake)
    task = client.get_task("parent0001", subtasks=True)
    assert task["closed"] is False
    assert [s["closed"] for s in task["subtasks"]] == [True, True]


# --- get_task --------------------------------------------------------------------------------


def test_get_task_with_subtasks_sends_the_two_include_keys(token):
    fake = FakeClickUp(routes={("GET", "/task/{task_id}"): "task-with-subtasks.json"})
    client, fake, _ = build(fake)
    client.get_task("parent0001", subtasks=True)
    client.get_task("parent0001")
    with_keys, without_keys = fake.calls("GET")
    assert with_keys["params"] == {
        "include_subtasks": ["true"],
        "include_markdown_description": ["true"],
    }
    assert without_keys["query"] == ""


def test_get_task_404_becomes_not_found_and_another_error_is_unchanged(token):
    client, _, _ = build(forced=[http(404)])
    with pytest.raises(api.ClickUpError) as caught:
        client.get_task("task0001")
    assert caught.value.reason == "not_found"
    client, _, _ = build(forced=[http(500)])
    with pytest.raises(api.ClickUpError) as caught:
        client.get_task("task0001")
    assert caught.value.reason == "http_500"
    assert build()[0].get_task("task0001")["id"] == "task0001"  # the passing case


@pytest.mark.parametrize("status", [401, 403])
def test_get_task_with_a_working_user_read_is_inaccessible_not_auth(token, status):
    client, fake, _ = build(forced=[http(status)])
    with pytest.raises(api.ClickUpError) as caught:
        client.get_task("task0001")
    assert caught.value.reason == "inaccessible"
    assert fake.paths("GET") == [
        "/task/task0001",
        "/user",
    ]  # the user read follows at once


@pytest.mark.parametrize("status", [401, 403])
def test_get_task_stays_auth_when_the_user_read_fails_too(token, status):
    client, fake, _ = build(forced=[http(status), http(status)])
    with pytest.raises(api.ClickUpError) as caught:
        client.get_task("task0001")
    assert caught.value.reason == "auth"
    assert fake.paths("GET") == ["/task/task0001", "/user"]


# --- get_comments ----------------------------------------------------------------------------


def comment_client(token_unused=None):
    fake = FakeClickUp(
        routes={("GET", "/task/{task_id}/comment"): comments_route(COMMENT_PAGES)}
    )
    return build(fake)


def test_get_comments_pages_back_with_start_and_start_id(token):
    client, fake, _ = comment_client()
    comments = client.get_comments("task0001", 0)
    assert len(comments) == 28
    first, second = fake.calls("GET")
    assert first["query"] == ""
    last_of_first_page = load_fixture("comments-page-25.json")["comments"][-1]
    assert second["params"] == {
        "start": [last_of_first_page["date"]],
        "start_id": [last_of_first_page["id"]],
    }
    assert [c["id"] for c in comments][:2] == ["comm0001", "comm0002"]  # newest first


def test_get_comments_stops_at_since_ms_and_keeps_a_comment_dated_exactly_then(token):
    dates = comment_dates()
    client, fake, _ = comment_client()
    kept = client.get_comments("task0001", dates[9])  # the tenth comment's own time
    assert len(kept) == 10 and len(fake.calls("GET")) == 1  # one page was enough
    client, fake, _ = comment_client()
    assert (
        len(client.get_comments("task0001", dates[9] + 1)) == 9
    )  # one ms later: older


def test_get_comments_ends_on_a_page_of_fewer_than_25(token):
    fake = FakeClickUp(
        routes={("GET", "/task/{task_id}/comment"): "comments-page-short.json"}
    )
    client, fake, _ = build(fake)
    assert len(client.get_comments("task0001", 0)) == 3
    assert len(fake.calls("GET")) == 1


def test_get_comments_raises_page_cap_at_the_cap(token):
    client, fake, _ = comment_client()
    with pytest.raises(api.ClickUpError) as caught:
        client.get_comments("task0001", 0, max_pages=1)
    assert caught.value.reason == "page_cap"
    assert len(fake.calls("GET")) == 1
    client, _, _ = comment_client()
    assert (
        len(client.get_comments("task0001", 0, max_pages=2)) == 28
    )  # the passing case


def test_get_comments_default_cap_is_twenty_pages(token):
    page = load_fixture(
        "comments-page-25.json"
    )  # a full page of fresh comments, forever
    fake = FakeClickUp(routes={("GET", "/task/{task_id}/comment"): page})
    client, fake, _ = build(fake)
    with pytest.raises(api.ClickUpError) as caught:
        client.get_comments("task0001", 0)
    assert caught.value.reason == "page_cap" and len(fake.calls("GET")) == 20


def test_get_comments_with_no_comment_is_an_empty_list_and_a_bad_date_is_bad_response(
    token,
):
    fake = FakeClickUp(routes={("GET", "/task/{task_id}/comment"): {"comments": []}})
    client, _, _ = build(fake)
    assert client.get_comments("task0001", 0) == []
    bad = {"comments": [{"id": "comm0001", "date": "soon"}]}
    fake = FakeClickUp(routes={("GET", "/task/{task_id}/comment"): bad})
    client, _, _ = build(fake)
    with pytest.raises(api.ClickUpError) as caught:
        client.get_comments("task0001", 0)
    assert caught.value.reason == "bad_response"


# --- the three writes ------------------------------------------------------------------------


def test_the_write_methods_send_the_right_calls_through_the_allow_list(token):
    client, fake, _ = build()
    assert client.create_task("list0001", {"name": "Example"})["id"] == "task0002"
    assert client.update_task("task0001", {"assignees": {"add": [9000001]}})
    assert client.post_comment("task0001", "hello")
    assert [(r["method"], r["path"]) for r in fake.writes()] == [
        ("POST", "/list/list0001/task"),
        ("PUT", "/task/task0001"),
        ("POST", "/task/task0001/comment"),
    ]
    assert fake.writes()[2]["body"] == {"comment_text": "hello"}


@pytest.mark.parametrize(
    "call",
    [
        lambda c: c.create_task("list0001", {}),
        lambda c: c.update_task("task0001", {}),
        lambda c: c.post_comment("task0001", "x"),
    ],
)
def test_a_write_method_with_no_allow_list_entry_sends_nothing(token, call):
    fake = FakeClickUp(routes=ROUTES)
    ft = FakeTime()
    client = api.Client(transport=fake, sleep=ft.sleep, clock=ft.clock, now=ft.now)
    with pytest.raises(api.ClickUpError) as caught:
        call(client)
    assert caught.value.reason == "not_allowed" and fake.requests == []


# --- no delete anywhere ----------------------------------------------------------------------


def test_there_is_no_delete_task_method_and_no_delete_literal_under_scripts():
    assert not hasattr(api.Client, "delete_task")
    assert literal_hits(SKILL / "scripts") == []


def literal_hits(folder):
    """Paths under ``folder`` that hold the HTTP method as a quoted string literal."""
    import re

    word = "DEL" + "ETE"  # spelled in two parts so this test file is not itself a hit
    pattern = re.compile(rf"""["']{word}["']""")
    hits = []
    for path in sorted(folder.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc":
            if pattern.search(path.read_text(encoding="utf-8")):
                hits.append(path.relative_to(folder).as_posix())
    return hits


def test_the_delete_literal_scan_finds_a_planted_literal(tmp_path):
    copy = tmp_path / "skill"
    shutil.copytree(SKILL, copy, ignore=shutil.ignore_patterns("__pycache__"))
    assert literal_hits(copy / "scripts") == []
    planted = copy / "scripts" / "lib" / "other.py"
    planted.write_text('METHOD = "DEL' + 'ETE"\n', encoding="utf-8")
    assert literal_hits(copy / "scripts") == ["lib/other.py"]
