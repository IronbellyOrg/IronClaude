"""Explicit external historical scores, using the existing acceptance convention."""

import shutil
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCORE_FILES = ("scores-blind.json", "scores-holdout.json", "scores-holdout-b.json")


def pytest_addoption(parser):
    parser.addoption(
        "--evidence-dir", help="External historical score bundle (required)"
    )


def pytest_configure(config):
    supplied = config.getoption("--evidence-dir")
    if not supplied:
        raise pytest.UsageError(
            "INCOMPLETE: --evidence-dir is required for historical acceptance"
        )
    root = Path(supplied).expanduser().resolve()
    if root.is_relative_to(ROOT) or ROOT.is_relative_to(root):
        raise pytest.UsageError(
            "INCOMPLETE: evidence must be supplied outside this checkout"
        )
    if not root.is_dir():
        raise pytest.UsageError(
            "INCOMPLETE: supplied evidence directory does not exist"
        )
    if any(p.is_symlink() for p in root.rglob("*")):
        raise pytest.UsageError(
            "INCOMPLETE: evidence directory must not contain symbolic links"
        )
    missing = [name for name in SCORE_FILES if not (root / name).is_file()]
    if missing:
        raise pytest.UsageError("INCOMPLETE: missing evidence: " + ", ".join(missing))


@pytest.fixture(autouse=True)
def prepared_rescore(tmp_path, monkeypatch, request):
    # Only source scripts come from the checkout. Never execute supplied code or
    # run a script next to the checkout's historical score files.
    scripts = ROOT / ".dev/issues/923/rescore"
    for name in ("compare.py", "compare-all12.py"):
        shutil.copyfile(scripts / name, tmp_path / name)
    evidence = Path(request.config.getoption("--evidence-dir")).expanduser().resolve()
    for name in SCORE_FILES:
        shutil.copyfile(evidence / name, tmp_path / name)
    monkeypatch.setattr(request.module, "RESCORE", tmp_path, raising=False)
