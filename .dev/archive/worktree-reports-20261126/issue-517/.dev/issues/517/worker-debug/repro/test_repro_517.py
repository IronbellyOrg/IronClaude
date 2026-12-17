"""Throwaway reproducer for issue 517 (not part of the repo test suite).

Reuses the real-proxy + scripted-gateway fixture of tests/unit/test_ccsession_tiers.py.
Each test states the CURRENT observed behaviour (so it passes today) and the
DESIRED behaviour is asserted by the *_desired tests (expected to FAIL today).
"""

import json

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[5] / "tests" / "unit"))
from test_ccsession_tiers import _ask, shim  # noqa: E402,F401

EFFORT_400 = (
    400,
    b'{"type":"error","error":{"type":"invalid_request_error","message":"This model always engages in thinking and cannot be disabled; please use low, high, or max"}}',
)
MEDIUM = {"thinking": {"type": "adaptive"}, "output_config": {"effort": "medium"}}


def test_current_effort_400_is_returned_and_next_model_never_tried(shim) -> None:  # noqa: F811
    gateway, start, log = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [EFFORT_400]
    status, body = _ask(base, "claude-gw-tier2", MEDIUM)
    assert status == 400
    assert "always engages in thinking" in json.loads(body)["error"]["message"]
    assert gateway.models_called() == ["muse-spark-1.3"]  # no fall-through
    assert "kind=request count=0" in log.read_text()  # classified, not parked


def test_desired_effort_400_reaches_next_model(shim) -> None:  # noqa: F811
    gateway, start, _ = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [EFFORT_400]
    status, _body = _ask(base, "claude-gw-tier2", MEDIUM)
    assert status == 200
