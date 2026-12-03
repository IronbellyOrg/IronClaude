"""A paid_real canary that costs nothing: it runs only when both switches are set.

It proves the gate end to end with the real pytest hooks: with no switch, or with only one,
it is skipped with the message that names both; with both it runs and passes.
"""

from __future__ import annotations

import os

import pytest

from tests.paid.budget import switches_on


@pytest.mark.paid_real
def test_the_gate_is_open_only_when_both_switches_are_set(request):
    assert request.config.getoption("--paid-run") is True
    assert switches_on(True, os.environ)
