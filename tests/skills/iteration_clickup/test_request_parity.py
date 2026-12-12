"""Parity of ``Client.request`` with the two other ClickUp clients (design section 16).

One ``FakeClickUp`` instance serves both ``clickup_claim.py``'s ``request`` (by patching
``urllib.request.urlopen``, as ``tests/skills/test_clickup_claim.py`` does) and
``Client.request`` (as ``transport=``): the same reason word for the same answer. A second
group runs the work report script's ``call()`` on the behaviours all three share, by outcome
and call count, because ``call()`` has no reason words. Where the helper differs on purpose
the difference is pinned in a case named for it.

Every value is made up and every wait is faked: no real wait and no socket.
"""

import importlib.util
import sys
import types
from pathlib import Path

import pytest

from .fake_clickup import BAD_BODY, TIMEOUT, URLERROR, FakeClickUp, http
from .loader import REPO, load_api

api = load_api()

TOKEN = "sentinel-made-up-token"
NOW = 1_000_000.0
CLAIM_SCRIPT = (
    REPO / "src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py"
)
WORK_REPORT_SCRIPT = (
    Path.home() / ".claude/skills/agent-work-report-protocol/scripts/clickup.py"
)


def load_by_path(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


claim = load_by_path("parity_clickup_claim", CLAIM_SCRIPT)


@pytest.fixture
def token(monkeypatch):
    monkeypatch.setenv("CLICKUP_API_TOKEN", TOKEN)


class Waits:
    """Fake ``sleep`` that records the waits and moves a fake ``now`` with them."""

    def __init__(self):
        self.sleeps = []
        self.epoch = NOW

    def sleep(self, seconds):
        self.sleeps.append(seconds)
        self.epoch += seconds

    def now(self):
        return self.epoch


def make_fake(forced=None):
    return FakeClickUp(
        routes={
            ("GET", "/user"): {"user": {"id": 9000001}},
            ("POST", "/task/{task_id}/comment"): {"id": "comm0001"},
        },
        forced=forced,
    )


def via_claim(monkeypatch, fake, method="GET", path="/user", body=None):
    """What ``clickup_claim.request`` gives for ``fake``: ``(body or reason, call count)``."""
    waits = Waits()
    monkeypatch.setattr(claim.urllib.request, "urlopen", fake)
    monkeypatch.setattr(claim.time, "sleep", waits.sleep)
    try:
        result = claim.request(method, claim.API + path, TOKEN, body)
    except claim.ClickUpError as error:
        result = error.reason
    return result, len(fake.requests)


def via_client(fake, method="GET", path="/user", body=None):
    """What ``Client.request`` gives for ``fake``: ``(body or reason, call count)``."""
    waits = Waits()
    client = api.Client(transport=fake, sleep=waits.sleep, now=waits.now)
    client.allow({("POST", "/task/task0001/comment")})
    try:
        result = client.request(method, path, body)
    except api.ClickUpError as error:
        result = error.reason
    return result, len(fake.requests)


# --- group 1: Client.request against clickup_claim.request, one fake serving both ---------

SHARED = [
    ("401", [http(401)], "auth", 1),
    ("403", [http(403)], "auth", 1),
    ("two 429s", [http(429), http(429)], "rate_limited", 2),
    ("404", [http(404)], "http_404", 1),
    ("a network error", [URLERROR], "network", 1),
    ("a timeout", [TIMEOUT], "network", 1),
    ("a bad body", [BAD_BODY], "bad_response", 1),
]


@pytest.mark.parametrize(
    "name, forced, reason, calls", SHARED, ids=[s[0] for s in SHARED]
)
def test_both_clients_give_the_same_reason_word_for_the_same_answer(
    token, monkeypatch, name, forced, reason, calls
):
    # the passing case beside it: a plain answer is the same body from both
    assert via_claim(monkeypatch, make_fake()) == ({"user": {"id": 9000001}}, 1)
    assert via_client(make_fake()) == ({"user": {"id": 9000001}}, 1)

    assert via_claim(monkeypatch, make_fake(list(forced))) == (reason, calls)
    assert via_client(make_fake(list(forced))) == (reason, calls)


def test_a_get_429_then_success_is_the_same_body_after_two_calls_from_both(
    token, monkeypatch
):
    forced = [http(429, **{"Retry-After": "2"})]
    assert via_claim(monkeypatch, make_fake(list(forced))) == (
        {"user": {"id": 9000001}},
        2,
    )
    assert via_client(make_fake(list(forced))) == ({"user": {"id": 9000001}}, 2)


def test_the_token_is_only_in_the_authorization_header_for_both(token, monkeypatch):
    for run in (lambda f: via_claim(monkeypatch, f), via_client):
        fake = make_fake([http(500, **{"X-Leak": TOKEN})])
        result, _ = run(fake)
        assert TOKEN not in str(result)
        assert TOKEN not in repr(
            fake.requests
        )  # the fake keeps only that a header was sent
        assert fake.requests[0]["has_auth"] is True


# --- group 2: the work report script's call() on the behaviours all three share --------------


@pytest.fixture
def work_report(monkeypatch):
    """The installed work report script, loaded with a stand-in ``common`` module (its own
    ``common.py`` reads that skill's ``config.json`` on import)."""
    if not WORK_REPORT_SCRIPT.is_file():
        pytest.skip(
            f"{WORK_REPORT_SCRIPT} is absent: the work report skill ships from the "
            "IronFlow repository and is not installed here"
        )
    stand_in = types.ModuleType("common")
    stand_in.CONFIG = {"person": "Test Person"}
    stand_in.QUIET_REASON = "quiet"
    stand_in.read_json = lambda path, default=None: default
    stand_in.state_dir = lambda: Path("/nonexistent-state-dir")
    stand_in.write_json = lambda path, value: None
    monkeypatch.setitem(sys.modules, "common", stand_in)
    module = load_by_path("parity_work_report_clickup", WORK_REPORT_SCRIPT)
    waits = Waits()
    monkeypatch.setattr(module.time, "sleep", waits.sleep)
    module.waits = waits
    return module


def via_call(module, monkeypatch, fake, method="GET", path="/v2/user", body=None):
    """What the script's ``call`` gives for ``fake``: ``(body or "error", call count)``."""
    monkeypatch.setattr(module.urllib.request, "urlopen", fake)
    try:
        result = module.call(method, path, body)
    except module.ClickUpError as error:
        assert TOKEN not in str(error)
        result = "error"
    return result, len(fake.requests)


def test_work_report_call_sends_the_token_only_in_the_header(
    token, monkeypatch, work_report
):
    fake = make_fake()
    assert via_call(work_report, monkeypatch, fake) == ({"user": {"id": 9000001}}, 1)
    assert fake.requests[0]["has_auth"] is True
    assert TOKEN not in repr(fake.requests)


@pytest.mark.parametrize("status", [401, 403, 404])
def test_work_report_call_treats_a_401_403_or_404_as_final_after_one_call(
    token, monkeypatch, work_report, status
):
    assert via_call(work_report, monkeypatch, make_fake([http(status)])) == ("error", 1)
    # and so does Client.request (the same outcome and call count)
    assert via_client(make_fake([http(status)]))[1] == 1


@pytest.mark.parametrize("failure", [TIMEOUT, http(500)], ids=["timeout", "5xx"])
def test_work_report_call_sends_a_post_that_failed_once(
    token, monkeypatch, work_report, failure
):
    post = ("POST", "/v2/task/task0001/comment", {"comment_text": "x"})
    assert via_call(work_report, monkeypatch, make_fake([failure]), *post) == (
        "error",
        1,
    )
    client_post = ("POST", "/task/task0001/comment", {"comment_text": "x"})
    assert via_client(make_fake([failure]), *client_post)[1] == 1


def test_work_report_call_retries_a_get_429_and_returns_the_body_after_two_calls(
    token, monkeypatch, work_report
):
    fake = make_fake([http(429)])
    assert via_call(work_report, monkeypatch, fake) == ({"user": {"id": 9000001}}, 2)
    assert work_report.waits.sleeps  # it waited (faked) before the retry


def test_a_429_on_a_post_is_retried_by_call_and_never_by_client(
    token, monkeypatch, work_report
):
    # the one place the helper is stricter on purpose (design section 14, rule 4): a 429 on
    # a POST is retried by the work report script's call() and is not by Client
    forced = [http(429, **{"Retry-After": "1"})]
    post_script = ("POST", "/v2/task/task0001/comment", {"comment_text": "x"})
    result, calls = via_call(
        work_report, monkeypatch, make_fake(list(forced)), *post_script
    )
    assert (result, calls) == ({"id": "comm0001"}, 2)
    post_client = ("POST", "/task/task0001/comment", {"comment_text": "x"})
    assert via_client(make_fake(list(forced)), *post_client) == ("rate_limited", 1)
