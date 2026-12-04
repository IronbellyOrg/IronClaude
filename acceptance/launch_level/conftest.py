"""Explicit external observation evidence, never checkout working records."""

import ast
from pathlib import Path

import pytest


def pytest_addoption(parser):
    parser.addoption(
        "--observation-evidence-dir",
        help="External authentic launch observation evidence directory (required)",
    )


def pytest_configure(config):
    supplied = config.getoption("--observation-evidence-dir")
    if not supplied:
        raise pytest.UsageError(
            "INCOMPLETE: --observation-evidence-dir is required for ship-gate acceptance"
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
        raise pytest.UsageError(
            "INCOMPLETE: supplied evidence directory does not exist"
        )
    if any(p.is_symlink() for p in root.rglob("*")):
        raise pytest.UsageError("INCOMPLETE: evidence must not contain symbolic links")
    # Derive required filenames from the unchanged authentic readers, not a second roster.
    source = Path(__file__).with_name("test_observations.py")
    tree = ast.parse(source.read_text())
    required = {
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and node.value.startswith("ob-")
        and node.value.endswith((".jsonl", ".tsv", ".txt", ".md"))
    }
    missing = sorted(name for name in required if not (root / name).is_file())
    if missing:
        raise pytest.UsageError("INCOMPLETE: missing evidence: " + ", ".join(missing))
    from acceptance.launch_level import test_observations

    test_observations.EVIDENCE = root
