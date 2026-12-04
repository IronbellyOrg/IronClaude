"""Explicit external plan tables, following the existing acceptance convention."""

from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
PLAN_FILES = ("cap-edits.yaml", "sweep-edits.yaml")


def pytest_addoption(parser):
    parser.addoption("--evidence-dir", help="External authentic plan tables (required)")


def pytest_configure(config):
    supplied = config.getoption("--evidence-dir")
    if not supplied:
        raise pytest.UsageError(
            "INCOMPLETE: --evidence-dir is required for historical acceptance"
        )
    path = Path(supplied).expanduser()
    root = path.resolve()
    if root.is_relative_to(ROOT) or ROOT.is_relative_to(root):
        raise pytest.UsageError(
            "INCOMPLETE: evidence must be supplied outside this checkout"
        )
    if not root.is_dir():
        raise pytest.UsageError(
            "INCOMPLETE: supplied evidence directory does not exist"
        )
    if path.is_symlink() or any(p.is_symlink() for p in root.rglob("*")):
        raise pytest.UsageError(
            "INCOMPLETE: evidence directory must not contain symbolic links"
        )
    missing = [name for name in PLAN_FILES if not (root / name).is_file()]
    if missing:
        raise pytest.UsageError("INCOMPLETE: missing evidence: " + ", ".join(missing))


@pytest.fixture
def plan_root(request):
    return Path(request.config.getoption("--evidence-dir")).expanduser().resolve()
