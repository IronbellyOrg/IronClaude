"""Routing checks only: these do not certify authentic launch observations."""

import ast
import runpy
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
ACCEPTANCE = ROOT / "acceptance/launch_level"


@pytest.mark.parametrize("supplied", [None, "empty", "checkout"])
def test_observation_acceptance_requires_external_evidence(supplied, tmp_path):
    configure = runpy.run_path(str(ACCEPTANCE / "conftest.py"))["pytest_configure"]
    value = {None: None, "empty": str(tmp_path), "checkout": str(ROOT)}[supplied]

    class Config:
        def getoption(self, name):
            assert name == "--observation-evidence-dir"
            return value

    with pytest.raises(pytest.UsageError, match="INCOMPLETE"):
        configure(Config())


def test_selected_production_gate_requires_every_authentic_observation():
    tree = ast.parse((ACCEPTANCE / "test_observations.py").read_text())
    functions = {
        node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)
    }
    authentic = {name for name in functions if name.startswith("test_ob_")}
    assert len(authentic) == 7  # two H1, H2, three H3, and CTX
    gate = functions["test_the_ship_gate_opens_only_when_its_observations_are_run__r33"]
    calls = {
        node.func.id
        for node in ast.walk(gate)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
    }
    assert authentic <= calls
    local = ast.parse(
        (ROOT / "tests/hooks/test_launch_level_observations.py").read_text()
    )
    assert not any(
        isinstance(node, ast.Attribute) and node.attr == "GOVERNED_LEVELS_ALLOWED"
        for node in ast.walk(local)
    )  # ordinary probe/rule results must not certify the live production gate
