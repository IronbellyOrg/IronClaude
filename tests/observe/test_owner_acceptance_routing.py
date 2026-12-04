"""Routing regressions, not evidence of historical owner approval."""

import ast
import runpy
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
ACCEPTANCE = ROOT / "acceptance/observe_owner"


@pytest.mark.parametrize("supplied", [None, "empty", "checkout", "missing", "symlink"])
def test_owner_acceptance_requires_external_authentic_records(supplied, tmp_path):
    configure = runpy.run_path(str(ACCEPTANCE / "conftest.py"))["pytest_configure"]
    link = tmp_path / "link"
    if supplied == "symlink":
        link.symlink_to(tmp_path, target_is_directory=True)
    value = {
        None: None,
        "empty": str(tmp_path),
        "checkout": str(ROOT),
        "missing": str(tmp_path / "missing"),
        "symlink": str(link),
    }[supplied]

    class Config:
        def getoption(self, name):
            assert name == "--observer-owner-evidence-root"
            return value

    with pytest.raises(pytest.UsageError, match="INCOMPLETE"):
        configure(Config())


def test_owner_and_link_checks_are_one_indivisible_acceptance():
    tree = ast.parse((ACCEPTANCE / "test_gates.py").read_text())
    functions = {
        node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)
    }
    tests = {name for name in functions if name.startswith("test_")}
    assert tests == {"test_owner_approval_and_release_gates"}
    calls = {
        node.func.id
        for node in ast.walk(functions["test_owner_approval_and_release_gates"])
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
    }
    assert calls == {"_check_owner_record", "_check_link_gate"}
    configure = ast.parse((ACCEPTANCE / "conftest.py").read_text())
    assert any(
        isinstance(node, ast.Tuple)
        and [item.value for item in node.elts if isinstance(item, ast.Constant)]
        == ["owner record", "gate record"]
        for node in ast.walk(configure)
    )  # preflight requires both citations before any acceptance node runs
