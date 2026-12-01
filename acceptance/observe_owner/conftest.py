"""Require both authentic historical records outside the checkout before collection."""

import re
from pathlib import Path

import pytest

import superclaude.cli.observe.commands as commands


def pytest_addoption(parser):
    parser.addoption(
        "--observer-owner-evidence-root",
        help="External authentic evidence root preserving the cited relative paths",
    )


def pytest_configure(config):
    supplied = config.getoption("--observer-owner-evidence-root")
    if not supplied:
        raise pytest.UsageError(
            "INCOMPLETE: --observer-owner-evidence-root is required for owner acceptance"
        )
    candidate = Path(supplied).expanduser()
    if any(p.is_symlink() for p in (candidate, *candidate.parents)):
        raise pytest.UsageError(
            "INCOMPLETE: evidence path must not contain symbolic links"
        )
    root = candidate.resolve()
    checkout = Path(__file__).resolve().parents[2]
    if root.is_relative_to(checkout) or checkout.is_relative_to(root):
        raise pytest.UsageError("INCOMPLETE: evidence must be outside this checkout")
    if not root.is_dir():
        raise pytest.UsageError("INCOMPLETE: supplied evidence root does not exist")
    text = Path(commands.__file__).read_text(encoding="utf-8")
    required = []
    for label in ("owner record", "gate record"):
        matches = re.findall(rf"{label}: (\S+)", text)
        if len(matches) != 1:
            raise pytest.UsageError(
                f"INCOMPLETE: expected exactly one {label} citation"
            )
        relative = Path(matches[0])
        if relative.is_absolute() or ".." in relative.parts:
            raise pytest.UsageError(
                "INCOMPLETE: evidence citation must be relative and contained"
            )
        target = root / relative
        if any(p.is_symlink() for p in (target, *target.parents)):
            raise pytest.UsageError(
                "INCOMPLETE: evidence must not contain symbolic links"
            )
        required.append(target)
    missing = [str(p.relative_to(root)) for p in required if not p.is_file()]
    if missing:
        raise pytest.UsageError("INCOMPLETE: missing evidence: " + ", ".join(missing))
    config._observer_owner_evidence_root = root


@pytest.fixture
def evidence_root(pytestconfig):
    return pytestconfig._observer_owner_evidence_root
