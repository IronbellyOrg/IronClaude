"""The ClickUp client: what it refuses to send, what it never retries, and how it pages."""

import pytest

from .fake_clickup import FakeClickUp, Response, http
from .loader import load_lib

api = load_lib("clickup_api")
TOKEN = "sentinel-made-up-token"


@pytest.fixture(autouse=True)
def token(monkeypatch):
    monkeypatch.setenv(api.TOKEN_VARIABLE, TOKEN)


def client(fake, sleeps=None):
    return api.Client(
        transport=fake,
        sleep=(sleeps if sleeps is not None else []).append,
        min_interval=0,
    )


def test_a_delete_or_a_time_entry_path_is_refused_before_anything_is_sent():
    fake = FakeClickUp()
    c = client(fake)
    with pytest.raises(ValueError):
        c.request("DELETE", "/task/abc")
    with pytest.raises(ValueError):
        c.request("GET", "/task/abc/time")
    with pytest.raises(api.ClickUpError) as err:
        c.request("GET", "/space/abc")
    assert err.value.reason == "not_allowed"
    assert fake.requests == []


def test_a_write_is_never_retried_and_a_lost_reply_is_unknown():
    fake = FakeClickUp(
        routes={("POST", "/list/{id}/task"): {"id": "t1"}},
        forced=[api_timeout()],
    )
    with pytest.raises(api.ClickUpError) as err:
        client(fake).create_task("l1", {"name": "x"})
    assert err.value.reason == "unknown"
    assert len(fake.requests) == 1


def api_timeout():
    from .fake_clickup import TIMEOUT

    return TIMEOUT


def test_a_get_that_is_rate_limited_waits_once_and_retries_once():
    fake = FakeClickUp(
        routes={("GET", "/task/{id}"): {"id": "t1"}},
        forced=[http(429, **{"Retry-After": "2"})],
    )
    sleeps = []
    assert client(fake, sleeps).get_task("t1")["id"] == "t1"
    assert sleeps == [2.0] and len(fake.requests) == 2
    again = FakeClickUp(
        routes={("GET", "/task/{id}"): {}}, forced=[http(429), http(429)]
    )
    with pytest.raises(api.ClickUpError) as err:
        client(again).get_task("t1")
    assert err.value.reason == "rate_limited"


def test_a_listing_pages_until_the_last_page_flag_and_stops_at_the_cap():
    pages = {
        "0": {"tasks": [{"id": "a"}], "last_page": False},
        "1": {"tasks": [{"id": "b"}], "last_page": True},
    }
    fake = FakeClickUp(
        routes={("GET", "/team/{id}/task"): lambda r: pages[r["params"]["page"][0]]}
    )
    tasks, complete = client(fake).list_tasks("w1", ["l1"], 5)
    assert [t["id"] for t in tasks] == ["a", "b"] and complete
    capped = client(
        FakeClickUp(routes={("GET", "/team/{id}/task"): lambda r: pages["0"]})
    )
    assert capped.list_tasks("w1", ["l1"], 2)[1] is False


def test_comments_are_paged_back_25_at_a_time():
    first = [
        {"id": str(i), "date": str(100 - i), "comment_text": "x"} for i in range(25)
    ]
    last = [{"id": "z", "date": "1", "comment_text": "y"}]

    def route(request):
        return {"comments": last if "start" in request["params"] else first}

    fake = FakeClickUp(routes={("GET", "/task/{id}/comment"): route})
    assert len(client(fake).get_comments("t1")) == 26
    assert fake.requests[1]["params"]["start"] == ["76"]


def test_a_task_that_is_not_there_or_hidden_is_told_apart():
    missing = FakeClickUp(routes={("GET", "/task/{id}"): Response(status=404)})
    with pytest.raises(api.ClickUpError) as err:
        client(missing).get_task("t1")
    assert err.value.reason == "not_found"
    hidden = FakeClickUp(
        routes={
            ("GET", "/task/{id}"): Response(status=403),
            ("GET", "/user"): {"user": {"id": 1}},
        }
    )
    with pytest.raises(api.ClickUpError) as err:
        client(hidden).get_task("t1")
    assert err.value.reason == "inaccessible"


def test_without_a_token_nothing_is_sent(monkeypatch):
    monkeypatch.delenv(api.TOKEN_VARIABLE)
    fake = FakeClickUp()
    with pytest.raises(api.ClickUpError) as err:
        client(fake).get_list("l1")
    assert err.value.reason == "auth" and fake.requests == []
