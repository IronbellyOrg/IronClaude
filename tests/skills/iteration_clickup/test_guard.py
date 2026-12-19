"""The environment and network guard of this folder (``guard.py``, used by ``conftest.py``),
and the cases that show the fake transport (``fake_clickup.py``) behaves as its callers need.

Every value here is a made-up sentinel; no real token is ever read or set.
"""

import json
import os
import socket
import urllib.error
import urllib.request

import pytest

from .conftest import scrub_env
from .fake_clickup import (
    BAD_BODY,
    TIMEOUT,
    FakeClickUp,
    Response,
    Sequence,
    http,
    load_fixture,
)
from .guard import GUARDED, apply_guard, block_network

SENTINEL = "sentinel-not-a-token"


def _all_three():
    return {name: SENTINEL for name in GUARDED}


def test_scrub_env_removes_all_three_for_a_probe_module():
    environ = _all_three()
    environ["UNRELATED"] = "kept"
    removed = scrub_env(environ, "test_probe_read.py")
    assert sorted(removed) == sorted(GUARDED)
    assert environ == {"UNRELATED": "kept"}


def test_scrub_env_keeps_all_three_for_the_live_module():
    environ = _all_three()
    assert scrub_env(environ, "test_live_smoke.py") == []
    assert environ == _all_three()


def test_scrub_env_on_an_empty_mapping_removes_nothing():
    environ = {}
    assert scrub_env(environ, "test_guard.py") == []
    assert environ == {}


def test_none_of_the_three_is_in_the_environment_of_this_module():
    # conftest.py's autouse fixture has run for this test: an exported real token or an
    # exported live-read opt-in never reaches a test of this folder
    assert not [name for name in GUARDED if name in os.environ]


def test_apply_guard_restores_the_variables_when_a_test_ends():
    with pytest.MonkeyPatch.context() as outer:
        outer.setenv("CLICKUP_API_TOKEN", SENTINEL)
        with pytest.MonkeyPatch.context() as inner:
            names = apply_guard(inner, os.environ, "test_probe_read.py")
            assert names == ["CLICKUP_API_TOKEN"]
            assert "CLICKUP_API_TOKEN" not in os.environ
        # the inner patch is undone: the variable is back (a plain deletion would not be undone)
        assert os.environ["CLICKUP_API_TOKEN"] == SENTINEL


def test_apply_guard_leaves_the_live_module_alone():
    with pytest.MonkeyPatch.context() as outer:
        outer.setenv("ITERCLICK_LIVE_READ", "1")
        with pytest.MonkeyPatch.context() as inner:
            assert apply_guard(inner, os.environ, "test_live_smoke.py") == []
            assert os.environ["ITERCLICK_LIVE_READ"] == "1"


def test_a_real_network_connection_is_refused():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        with pytest.raises(RuntimeError, match="blocked by the test guard"):
            sock.connect(("127.0.0.1", 9))
        with pytest.raises(RuntimeError, match="blocked by the test guard"):
            sock.connect_ex(("127.0.0.1", 9))
    finally:
        sock.close()


def test_a_local_socket_pair_still_works():
    left, right = socket.socketpair()
    try:
        left.sendall(b"ok")
        assert right.recv(2) == b"ok"
    finally:
        left.close()
        right.close()


def test_the_live_module_gets_no_network_block():
    with pytest.MonkeyPatch.context() as mp:
        assert block_network(mp, "test_live_smoke.py") is False
        assert block_network(mp, "test_probe_read.py") is True


# --- the fake transport ---------------------------------------------------------------


def _get(fake, path, token=SENTINEL):
    req = urllib.request.Request(f"https://api.clickup.com/api/v2{path}", method="GET")
    if token:
        req.add_header("Authorization", token)
    with fake(req, timeout=30) as resp:
        return json.loads(resp.read())


def test_fake_serves_the_recorded_user_and_never_keeps_the_authorization_value():
    fake = FakeClickUp()
    assert _get(fake, "/user") == load_fixture("user.json")
    assert fake.calls()[0]["has_auth"] is True
    assert SENTINEL not in json.dumps(fake.requests)


def test_fake_records_a_request_without_authorization_as_such():
    fake = FakeClickUp()
    _get(fake, "/user", token=None)
    assert fake.calls("GET")[0]["has_auth"] is False


def test_fake_forced_429_carries_the_reset_header_then_passes_through():
    fake = FakeClickUp(forced=[http(429, **{"X-RateLimit-Reset": "1000"})])
    with pytest.raises(urllib.error.HTTPError) as caught:
        _get(fake, "/user")
    assert caught.value.code == 429
    assert caught.value.headers["X-RateLimit-Reset"] == "1000"
    assert _get(fake, "/user")["user"]["id"] == 9000001  # the next call is served


def test_fake_forced_timeout_and_unreadable_body():
    fake = FakeClickUp(forced=[TIMEOUT, BAD_BODY])
    with pytest.raises(TimeoutError):
        _get(fake, "/user")
    with pytest.raises(json.JSONDecodeError):
        _get(fake, "/user")


def test_fake_sets_the_remaining_header_when_asked():
    fake = FakeClickUp(remaining="0", reset="2000")
    req = urllib.request.Request("https://api.clickup.com/api/v2/user", method="GET")
    with fake(req, timeout=30) as resp:
        assert resp.headers["X-RateLimit-Remaining"] == "0"
        assert resp.headers["X-RateLimit-Reset"] == "2000"


def test_fake_paths_templates_sequences_and_writes():
    fake = FakeClickUp(
        routes={
            ("GET", "/task/{task_id}"): Sequence(
                [{"id": "task0001"}, Response({"id": "task0002"})]
            ),
            ("POST", "/task/{task_id}/comment"): {"id": "comm0001"},
        }
    )
    assert _get(fake, "/task/task0009")["id"] == "task0001"
    assert _get(fake, "/task/task0009")["id"] == "task0002"
    assert _get(fake, "/task/task0009")["id"] == "task0002"  # the last one repeats
    post = urllib.request.Request(
        "https://api.clickup.com/api/v2/task/task0009/comment",
        data=json.dumps({"comment_text": "hello"}).encode(),
        method="POST",
    )
    with fake(post, timeout=30) as resp:
        assert json.loads(resp.read()) == {"id": "comm0001"}
    assert [r["path"] for r in fake.writes()] == ["/task/task0009/comment"]
    assert fake.writes()[0]["body"] == {"comment_text": "hello"}


def test_fake_refuses_a_request_nobody_routed():
    with pytest.raises(AssertionError, match="unexpected request"):
        _get(FakeClickUp(), "/list/list0001")
