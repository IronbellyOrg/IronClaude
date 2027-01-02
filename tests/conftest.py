"""
Pytest configuration and shared fixtures for SuperClaude tests

This file is automatically loaded by pytest and provides
shared fixtures available to all test modules.
"""

import os
import re
from pathlib import Path

import pytest

from tests.ci_support.lanes import exclusions
from tests.ci_support.record import Recorder
from tests.paid.budget import SKIP_REASON, switches_on

# Exclude tests that require optional dependencies not in the project's declared deps
# ("sprint/test_property_based.py" requires 'hypothesis', which is not a declared dependency).
# The list is built from the exclusion source tests/ci_support/lanes.yaml, which stores paths
# relative to the repository root; pytest wants them relative to this folder (issue 1420, N-13).
collect_ignore = [
    path.removeprefix("tests/") for path in exclusions("ignore-everywhere")
]

DEV_FETCH = "git submodule update --init --checkout .dev"


def _dev_is_submodule(root: Path) -> bool:
    modules = root / ".gitmodules"
    return modules.is_file() and ".dev" in modules.read_text("utf-8").split()


def dev_unfetched(root: Path) -> bool:
    """True when ``.dev`` is a submodule of ``root`` and its checkout is not there."""
    return _dev_is_submodule(root) and not (root / ".dev" / ".git").exists()


def require_dev(root: Path) -> None:
    """Skip when ``.dev`` is absent, as in a checkout that did not fetch it."""
    dev = root / ".dev"
    if dev_unfetched(root) or not dev.is_dir() or not any(dev.iterdir()):
        pytest.skip(f".dev is not fetched; run: {DEV_FETCH}", allow_module_level=True)


_DEV_ROOT = Path(__file__).resolve().parents[1]


def _missing_dev_file(error: BaseException | None) -> bool:
    while error is not None:
        if isinstance(error, FileNotFoundError) and error.filename is not None:
            if (_DEV_ROOT / str(error.filename)).is_relative_to(_DEV_ROOT / ".dev"):
                return True
        error = error.__cause__ or error.__context__
    return False


# How the tests' own skips say a file under .dev is not there.
_ABSENT_WORDS = (
    "in this checkout",
    "snapshot folder",
    "registry file is absent",
    "stored raw data",
    "issue summary is absent",
    "no committed snapshot",
)
# A path under this checkout's .dev; the same name inside another absolute path is not one.
_DEV_PATH = re.compile(rf"(?:(?<![\w/])|{re.escape(str(_DEV_ROOT))}/)\.dev\b")


def _name_the_fetch(report) -> None:
    """A skip for a missing ``.dev`` file also says how to fetch ``.dev``."""
    if isinstance(report.longrepr, tuple):
        path, line, reason = report.longrepr
        missing = bool(_DEV_PATH.search(reason)) or any(
            words in reason for words in _ABSENT_WORDS
        )
        if missing and DEV_FETCH not in reason:
            report.longrepr = (
                path,
                line,
                f"{reason}; .dev is not fetched: {DEV_FETCH}",
            )


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    """With ``.dev`` not fetched, a test that opened a file under it is skipped."""
    report = yield
    if report.skipped and dev_unfetched(_DEV_ROOT):
        _name_the_fetch(report)
    if report.failed and call.excinfo and dev_unfetched(_DEV_ROOT):
        if _missing_dev_file(call.excinfo.value):
            report.outcome = "skipped"
            report.longrepr = (
                str(item.path),
                0,
                f"Skipped: .dev is not fetched; run: {DEV_FETCH}",
            )
    return report


@pytest.hookimpl(wrapper=True)
def pytest_make_collect_report(collector):
    """The same for a module that reads a ``.dev`` file while it is imported."""
    report = yield
    if report.skipped and dev_unfetched(_DEV_ROOT):
        _name_the_fetch(report)
    if report.failed and dev_unfetched(_DEV_ROOT):
        text = str(report.longrepr)
        if "FileNotFoundError" in text and f"{_DEV_ROOT}/.dev/" in text:
            report.outcome = "skipped"
            report.longrepr = (
                str(collector.path),
                0,
                f"Skipped: .dev is not fetched; run: {DEV_FETCH}",
            )
    return report


def dev_ignore_target(root: Path, path: str) -> tuple[Path, str]:
    """Where ``git check-ignore`` answers for ``path`` (under ``.dev/``), and as what.

    A fetched submodule answers for its own files, by its own rules.
    """
    if not _dev_is_submodule(root):
        return root, path
    require_dev(root)
    return root / ".dev", path.removeprefix(".dev/")


# Repo paths used by the FU-002 pollution-snapshot guard. Defined here (not in
# tests/unit/test_reflexion_pollution_guard.py) because the session-scoped
# autouse fixture must live in a conftest.py to fire at true session start —
# placing it in a test module defers its SETUP until the first test from that
# module is collected, which would miss any pollution from earlier-collected
# modules (e.g. tests/unit/test_reflexion.py, which sorts before this guard).
_FU002_REPO_ROOT = Path(__file__).resolve().parents[1]
_FU002_MISTAKES_DIR = _FU002_REPO_ROOT / "docs" / "mistakes"
_FU002_SOLUTIONS_FILE = _FU002_REPO_ROOT / "docs" / "memory" / "solutions_learned.jsonl"


def pytest_addoption(parser):
    """The first of the two switches of the paid suite (issue 980); the second is the env var."""
    parser.addoption(
        "--paid-run",
        action="store_true",
        default=False,
        help="Allow tests marked paid_real (real model sessions that cost money). "
        "They also need IRONCLAUDE_PAID_RUN=1.",
    )
    parser.addoption(
        "--ci-record",
        action="store",
        default=None,
        metavar="DIR",
        help="Write record.json (collected and deselected ids) and timing-<worker>.json "
        "into DIR (issue 1420). Without it nothing is created.",
    )


# The recorder of --ci-record (tests/ci_support/record.py). The hooks below are thin wrappers that
# delegate only when the option is set, so a run without it creates no file and changes nothing.
_RECORDER = None


def pytest_configure(config):
    global _RECORDER
    folder = config.getoption("--ci-record")
    _RECORDER = Recorder(folder, config) if folder else None


def pytest_deselected(items):
    if _RECORDER is not None:
        _RECORDER.pytest_deselected(items)


def pytest_collectreport(report):
    if _RECORDER is not None:
        _RECORDER.pytest_collectreport(report)


def pytest_collection_finish(session):
    if _RECORDER is not None:
        _RECORDER.pytest_collection_finish(session)


def pytest_runtest_logreport(report):
    if _RECORDER is not None:
        _RECORDER.pytest_runtest_logreport(report)


def pytest_sessionfinish(session):
    if _RECORDER is not None:
        _RECORDER.pytest_sessionfinish(session)


_SPEED_CASES = "test_launch_level_guard_speed.py"


def spread_speed_cases(items):
    """Put one of the long speed cases at the start of each quarter of the run.

    CI runs 4 processes and pytest-xdist's worksteal first hands each one a consecutive quarter of
    the collected tests. Side by side, the four cases (50 to 90 s each) ran two to a process
    whenever their group held anything else (issue 1420).
    """
    slow = [item for item in items if item.path.name == _SPEED_CASES]
    if not slow:
        return
    ordered = [item for item in items if item.path.name != _SPEED_CASES]
    for k, item in enumerate(slow):
        ordered.insert(k * len(items) // len(slow), item)
    items[:] = ordered


def pytest_collection_modifyitems(config, items):
    """Spread the speed cases; skip every ``paid_real`` test unless BOTH switches are set."""
    spread_speed_cases(items)
    if switches_on(config.getoption("--paid-run"), os.environ):
        return
    skip = pytest.mark.skip(reason=SKIP_REASON)
    for item in items:
        if "paid_real" in item.keywords:
            item.add_marker(skip)


@pytest.fixture(scope="session", autouse=True)
def _pollution_snapshot():
    """
    FU-002 regression guard — capture pre-session state of the reflexion
    storage paths and assert on session teardown that they were not mutated
    during the test run.

    Snapshots are DYNAMIC (captured at session start) so the test survives
    developers with different local pollution levels and any future
    deliberate edit to those files. No hard-coded baselines.

    Lives in ``tests/conftest.py`` (not in the guard test module) so
    pytest fires its SETUP before the first test of the session runs.
    A session-scoped autouse fixture in a test module is instantiated
    only when that module's first test is collected, which would let
    earlier-alphabetical modules pollute the repo before the snapshot
    is taken. See PR #59 review comment 3265618099.

    Both paths are guarded by ``.exists()`` so the fixture is a no-op
    on a fresh checkout where the cleansed paths do not yet exist.
    """
    pre_mistakes = (
        sorted(p.name for p in _FU002_MISTAKES_DIR.glob("*.md"))
        if _FU002_MISTAKES_DIR.exists()
        else []
    )
    pre_size = (
        _FU002_SOLUTIONS_FILE.stat().st_size if _FU002_SOLUTIONS_FILE.exists() else 0
    )

    yield

    post_mistakes = (
        sorted(p.name for p in _FU002_MISTAKES_DIR.glob("*.md"))
        if _FU002_MISTAKES_DIR.exists()
        else []
    )
    post_size = (
        _FU002_SOLUTIONS_FILE.stat().st_size if _FU002_SOLUTIONS_FILE.exists() else 0
    )

    added_files = sorted(set(post_mistakes) - set(pre_mistakes))
    assert not added_files, (
        f"Test session polluted {_FU002_MISTAKES_DIR}: "
        f"{len(added_files)} new file(s): {added_files}"
    )

    assert post_size == pre_size, (
        f"Test session polluted {_FU002_SOLUTIONS_FILE}: "
        f"{post_size - pre_size} new bytes "
        f"(pre={pre_size}, post={post_size})"
    )


@pytest.fixture(autouse=True)
def _start_mark_home(tmp_path_factory, monkeypatch):
    """No test may write a start mark under the real account home (issue 985).

    Forked children inherit the patch; a spawned or ``-c`` child must patch
    ``start_mark._account_home`` itself.
    """
    from superclaude.cli.issue_pipeline import start_mark

    home = tmp_path_factory.mktemp("account-home")
    monkeypatch.setattr(start_mark, "_account_home", lambda: home)
    return home


@pytest.fixture(autouse=True)
def _redirect_reflexion_writes(tmp_path, monkeypatch):
    """
    Autouse safety net — redirect all ReflexionPattern writes into tmp_path.

    Sets ``REFLEXION_OUTPUT_DIR=<tmp_path>/docs/memory`` for every test so
    any ``ReflexionPattern()`` constructed without an explicit ``memory_dir``
    argument resolves its storage path inside the per-test tmp_path instead
    of the repository's ``docs/memory/``.

    Three pollution vectors covered:
      1. The ``reflexion_pattern`` fixture in
         ``src/superclaude/pytest_plugin.py`` (belt-and-suspenders —
         that fixture also sets the env var, but this autouse catches any
         test that doesn't consume the fixture).
      2. The ``pytest_runtest_makereport`` hook in
         ``src/superclaude/pytest_plugin.py`` which constructs a
         bare ``ReflexionPattern()`` for any failing
         ``@pytest.mark.reflexion`` test.
      3. The bare ``ReflexionPattern()`` constructions in
         ``tests/unit/test_reflexion.py``.

    Production-mirroring layout: ``memory_dir = tmp_path / "docs" / "memory"``,
    so ``mistakes_dir = memory_dir.parent / "mistakes" = tmp_path / "docs" /
    "mistakes"`` — sibling directories rooted in the per-test tmp_path,
    matching the production ``docs/memory/`` + ``docs/mistakes/`` layout
    used by ``ReflexionPattern``.
    """
    # Do not pre-create the directory; ``ReflexionPattern`` creates it when it
    # first records. Pre-creating here
    # would collide with sibling fixtures (e.g. ``temp_memory_dir``,
    # ``pm_context``) that call ``mkdir(parents=True)`` without
    # ``exist_ok=True`` on the same tmp_path-rooted directory.
    memory_dir = tmp_path / "docs" / "memory"
    monkeypatch.setenv("REFLEXION_OUTPUT_DIR", str(memory_dir))


@pytest.fixture
def sample_context():
    """
    Provide a sample context for confidence checking tests

    Returns:
        Dict with test context including various checks
    """
    return {
        "test_name": "test_sample_feature",
        "test_file": __file__,
        "duplicate_check_complete": True,
        "architecture_check_complete": True,
        "official_docs_verified": True,
        "oss_reference_complete": True,
        "root_cause_identified": True,
        "markers": ["unit", "confidence_check"],
    }


@pytest.fixture
def low_confidence_context():
    """
    Provide a context that should result in low confidence

    Returns:
        Dict with incomplete checks
    """
    return {
        "test_name": "test_unclear_feature",
        "test_file": __file__,
        "duplicate_check_complete": False,
        "architecture_check_complete": False,
        "official_docs_verified": False,
        "oss_reference_complete": False,
        "root_cause_identified": False,
        "markers": ["unit"],
    }


@pytest.fixture
def sample_implementation():
    """
    Provide a sample implementation for self-check validation

    Returns:
        Dict with implementation details
    """
    return {
        "tests_passed": True,
        "test_output": "✅ 5 tests passed in 0.42s",
        "requirements": ["Feature A", "Feature B", "Feature C"],
        "requirements_met": ["Feature A", "Feature B", "Feature C"],
        "assumptions": ["API returns JSON", "Database is PostgreSQL"],
        "assumptions_verified": ["API returns JSON", "Database is PostgreSQL"],
        "evidence": {
            "test_results": "✅ All tests passing",
            "code_changes": ["file1.py", "file2.py"],
            "validation": "Linting passed, type checking passed",
        },
        "status": "complete",
    }


@pytest.fixture
def failing_implementation():
    """
    Provide a failing implementation for self-check validation

    Returns:
        Dict with failing implementation details
    """
    return {
        "tests_passed": False,
        "test_output": "",
        "requirements": ["Feature A", "Feature B", "Feature C"],
        "requirements_met": ["Feature A"],
        "assumptions": ["API returns JSON", "Database is PostgreSQL"],
        "assumptions_verified": ["API returns JSON"],
        "evidence": {},
        "status": "complete",
        "errors": ["TypeError in module X"],
    }


@pytest.fixture
def temp_memory_dir(tmp_path):
    """
    Create temporary memory directory structure for PM Agent tests

    Args:
        tmp_path: pytest's temporary path fixture

    Returns:
        Path to temporary memory directory
    """
    memory_dir = tmp_path / "docs" / "memory"
    memory_dir.mkdir(parents=True)

    # Create empty memory files
    (memory_dir / "pm_context.md").write_text("# PM Context\n")
    (memory_dir / "last_session.md").write_text("# Last Session\n")
    (memory_dir / "next_actions.md").write_text("# Next Actions\n")
    (memory_dir / "reflexion.jsonl").write_text("")

    return memory_dir
