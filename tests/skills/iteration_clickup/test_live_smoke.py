"""The opt-in live smoke test of the read probe (design section 16, first clause).

Skipped, with a stated reason, unless all three are set in the environment: the opt-in
``ITERCLICK_LIVE_READ=1``, the ClickUp token variable, and ``ITERCLICK_LIVE_CONFIG`` (the
path of a team file). With them present it runs the read probe against the real ClickUp
into a temporary folder and checks only that the one line is ``ITERCLICK probe ok``, that
every request was a ``GET``, and that every written file passes the same scrub rule as
``test_probe_read.py``. The read options that record facts (a parent task, two subtask
ids) are not passed here: the owner runs the verb by hand with them.

This is the one module the guard of ``conftest.py`` leaves alone (it must see those
variables and a real socket). It writes nothing and sets no token value. The write probe
and its cleanup belong to the write half and are not here. The static cases at the end
make no call.
"""

import json
import os
import urllib.request
from pathlib import Path

import pytest

from . import idrules
from .loader import load_api, load_iterclick

api = load_api()
iterclick = load_iterclick()

TOKEN_VARIABLE = "CLICKUP_API_TOKEN"
OPT_IN = "ITERCLICK_LIVE_READ"
CONFIG_VARIABLE = "ITERCLICK_LIVE_CONFIG"
SKIP_REASON = (
    f"the live read probe is opt-in: set {OPT_IN}=1, the ClickUp token variable and "
    f"{CONFIG_VARIABLE} (the path of a team file)"
)


def opted_in(environ):
    """True only when the opt-in is exactly ``1`` and the token and the team file path are set."""
    return (
        environ.get(OPT_IN) == "1"
        and bool((environ.get(TOKEN_VARIABLE) or "").strip())
        and bool((environ.get(CONFIG_VARIABLE) or "").strip())
    )


class RecordingUrlopen:
    """The real ``urlopen`` for ``GET`` only: it records the method, and refuses any other."""

    def __init__(self):
        self.methods = []

    def __call__(self, req, timeout=None):
        method = req.get_method()
        self.methods.append(method)
        if (
            method != "GET"
        ):  # fail closed: a non-GET request never reaches the real service
            raise RuntimeError(f"the live read test refuses a {method} request")
        return urllib.request.urlopen(req, timeout=timeout)


@pytest.mark.skipif(not opted_in(os.environ), reason=SKIP_REASON)
def test_the_live_read_probe_reads_only_and_writes_scrubbed_files(capsys, tmp_path):
    transport = RecordingUrlopen()
    out = tmp_path / "live"
    code = iterclick.main(
        ["probe", "--config", os.environ[CONFIG_VARIABLE], "--out", str(out)],
        transport=transport,
    )
    lines = capsys.readouterr().out.strip().splitlines()
    assert code == 0 and len(lines) == 1, lines
    assert lines[0].startswith("ITERCLICK probe ok")
    assert transport.methods and set(transport.methods) == {"GET"}
    written = sorted(p for p in out.rglob("*.json"))
    assert written
    for path in written:
        found = idrules.problems(json.loads(path.read_text(encoding="utf-8")))
        assert found == [], (path.name, found)


# --- static cases: the gate and the shape of this file; none makes a call ---------------------


@pytest.mark.parametrize(
    "environ",
    [
        {},
        {OPT_IN: "1"},
        {OPT_IN: "1", TOKEN_VARIABLE: "x"},
        {OPT_IN: "1", CONFIG_VARIABLE: "/some/team.json"},
        {TOKEN_VARIABLE: "x", CONFIG_VARIABLE: "/some/team.json"},
        {OPT_IN: "0", TOKEN_VARIABLE: "x", CONFIG_VARIABLE: "/some/team.json"},
        {OPT_IN: "true", TOKEN_VARIABLE: "x", CONFIG_VARIABLE: "/some/team.json"},
        {OPT_IN: "1", TOKEN_VARIABLE: " ", CONFIG_VARIABLE: "/some/team.json"},
        {OPT_IN: "1", TOKEN_VARIABLE: "x", CONFIG_VARIABLE: ""},
    ],
)
def test_the_opt_in_needs_all_three_variables_and_exactly_one(environ):
    assert opted_in(environ) is False
    # the passing case beside it
    assert opted_in(
        {OPT_IN: "1", TOKEN_VARIABLE: "x", CONFIG_VARIABLE: "/some/team.json"}
    )


def test_the_live_transport_refuses_a_non_get_request_before_sending_it(monkeypatch):
    def no_send(*args, **kwargs):
        raise AssertionError("the request must not be sent")

    monkeypatch.setattr(urllib.request, "urlopen", no_send)
    transport = RecordingUrlopen()
    request = urllib.request.Request("https://example.invalid/x", method="PATCH")
    with pytest.raises(RuntimeError):
        transport(request, timeout=1)
    assert transport.methods == ["PATCH"]


def test_this_file_holds_no_write_call_and_no_write_half_option():
    text = Path(__file__).read_text(encoding="utf-8")  # this very file
    # the forbidden words are spelled in two parts so that this scan does not find itself
    forbidden = ["--scratch" + "-list", "--clean" + "up", '"PO' + 'ST"', '"P' + 'UT"']
    forbidden += [
        "p" + "k_",
        "post_" + "comment",
        "create_" + "task",
        "update_" + "task",
    ]
    for word in forbidden:
        assert word not in text, word
    assert "CLICKUP" + "_API_TOKEN = " not in text  # no token value is set here
