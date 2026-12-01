"""Explicit external evidence only; never falls back to checkout records."""

from pathlib import Path

import pytest

from acceptance.estimate import inputs


def pytest_addoption(parser):
    parser.addoption(
        "--evidence-dir", help="External estimation evidence directory (required)"
    )


def pytest_configure(config):
    supplied = config.getoption("--evidence-dir")
    if not supplied:
        raise pytest.UsageError(
            "INCOMPLETE: --evidence-dir is required for historical acceptance"
        )
    root = Path(supplied).expanduser().resolve()
    checkout = Path(__file__).resolve().parents[2]
    if root.is_relative_to(checkout) or checkout.is_relative_to(root):
        raise pytest.UsageError(
            "INCOMPLETE: evidence must be supplied outside this checkout"
        )
    if not root.is_dir():
        raise pytest.UsageError(
            "INCOMPLETE: supplied evidence directory does not exist"
        )
    # Refuse links before any historical module discovers or opens its inputs.
    if any(p.is_symlink() for p in root.rglob("*")):
        raise pytest.UsageError(
            "INCOMPLETE: evidence directory must not contain symbolic links"
        )
    required = [
        "policy.json",
        "policy-hash.txt",
        "subsystems.json",
        "evidence/estimator-status.md",
        "evidence/registry-per-claim.md",
        "evidence/issue-838-summary.md",
        "dataset/4af79006e845/raw-manifest.json",
        "dataset/4af79006e845/raw",
    ]
    required += [
        f"dataset/4ee616f7a807/{name}"
        for name in (
            "dataset.jsonl",
            "manifest.json",
            "rejects.jsonl",
            "table.json",
            "table-report.md",
        )
    ]
    missing = [name for name in required if not (root / name).exists()]
    if missing:
        raise pytest.UsageError("INCOMPLETE: missing evidence: " + ", ".join(missing))
    for name in ("survey.json", "manifest.json", "acquire-summary.json"):
        if not any((root / "dataset").glob(f"*/{name}")):
            raise pytest.UsageError(f"INCOMPLETE: no historical {name} supplied")
    inputs.ROOT = root
