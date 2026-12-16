"""The scratch-root leak snapshot ignores other tests' fixture folders.

The rejection tests (``test_schema_id_rejection.py``, ``test_schema_validate.py``)
snapshot ``/tmp/eval-runs`` before and after a schema rejection and fail on any
difference. Under pytest-xdist another worker's ``allowlisted_output_dir`` fixture
writes into ``/tmp/eval-runs/pytest-<12-hex>/`` at the same time, so the old snapshot
saw those writes as a leak (PR 1326, four CI runs in a row).

These tests pin both sides of the fix: a concurrent fixture writer is ignored, and a
write made by the code under test is still caught.
"""

from __future__ import annotations

import ast
import re
from collections.abc import Callable
from pathlib import Path

import pytest

import superclaude.cli.eval as eval_pkg
from superclaude.cli.eval import SchemaError, validate_manifest

FIXTURES_DIR = Path(__file__).resolve().parent / "fixtures"
EVAL_SRC = Path(eval_pkg.__file__).resolve().parent
Snapshot = Callable[..., set[str]]
# A literal that starts a fixture-style folder name, alone or as a path segment.
_FIXTURE_STYLE = re.compile(r"(?:^|/)pytest-")


def test_concurrent_fixture_writer_is_not_a_leak(
    scratch_snapshot: Snapshot, tmp_path: Path
) -> None:
    root = tmp_path / "eval-runs"
    root.mkdir()
    before = scratch_snapshot(root)

    # Another worker's allowlisted_output_dir fixture and its test output.
    other = root / "pytest-eb4f25e5f0ac" / "no-pty-all" / ".dev" / "eval-runs"
    other.mkdir(parents=True)
    (other / "summary.json").write_text("{}", encoding="utf-8")

    assert scratch_snapshot(root) == before


def test_concurrent_fixture_writer_under_real_root_is_not_a_leak(
    scratch_snapshot: Snapshot, allowlisted_output_dir: Path
) -> None:
    """Same race against the real ``/tmp/eval-runs`` the rejection tests use."""

    before = scratch_snapshot()
    (allowlisted_output_dir / "no-pty-all").mkdir()
    (allowlisted_output_dir / "no-pty-all" / "summary.json").write_text("{}")
    assert scratch_snapshot() == before


def test_rejection_stays_clean_while_a_fixture_writer_runs(
    scratch_snapshot: Snapshot, allowlisted_output_dir: Path
) -> None:
    """The rejection tests' own shape: snapshot, reject, concurrent write, snapshot."""

    before = scratch_snapshot()
    with pytest.raises(SchemaError):
        validate_manifest(FIXTURES_DIR / "missing_name_suite.yaml")
    (allowlisted_output_dir / "late-write").write_text("x", encoding="utf-8")
    assert scratch_snapshot() == before


@pytest.mark.parametrize(
    "leak",
    [
        "stray-run",  # the rejection path wrote its own entry
        "pytest-short",  # looks like a fixture folder but is not one
        "pytest-eb4f25e5f0ac.bak",  # same prefix, extra suffix
        "other/pytest-eb4f25e5f0ac",  # fixture-style name below the top level
    ],
)
def test_real_write_by_the_code_under_test_is_still_caught(
    scratch_snapshot: Snapshot, tmp_path: Path, leak: str
) -> None:
    root = tmp_path / "eval-runs"
    root.mkdir()
    before = scratch_snapshot(root)

    target = root / leak
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("leak", encoding="utf-8")

    assert scratch_snapshot(root) - before, leak


def test_write_inside_pre_existing_non_fixture_folder_is_caught(
    scratch_snapshot: Snapshot, tmp_path: Path
) -> None:
    root = tmp_path / "eval-runs"
    (root / "old-run").mkdir(parents=True)
    before = scratch_snapshot(root)

    (root / "old-run" / "new.txt").write_text("leak", encoding="utf-8")

    assert scratch_snapshot(root) - before


def test_missing_root_is_an_empty_snapshot(
    scratch_snapshot: Snapshot, tmp_path: Path
) -> None:
    assert scratch_snapshot(tmp_path / "does-not-exist") == set()


def _fixture_style_literals(source: str) -> list[str]:
    """String literals (f-string pieces included) that start a ``pytest-`` name."""

    return [
        node.value
        for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and _FIXTURE_STYLE.search(node.value)
    ]


@pytest.mark.parametrize(
    "source",
    [
        'p = "pytest-eb4f25e5f0ac"',
        'p = f"pytest-{n}"',
        'p = f"/tmp/eval-runs/pytest-{n}"',
    ],
)
def test_fixture_style_scan_flags_a_violating_literal(source: str) -> None:
    assert _fixture_style_literals(source)


def test_fixture_style_scan_ignores_clean_source() -> None:
    assert _fixture_style_literals('p = "stray-run"\nq = f"{n}-x"') == []


def test_no_eval_source_mints_a_fixture_style_folder_name() -> None:
    """The snapshot hides top-level ``pytest-<12-hex>`` folders (see conftest).

    That is safe only if the code under test never makes such a name, so fail
    here if any eval source starts to.
    """

    files = sorted(EVAL_SRC.rglob("*.py"))
    assert files, f"no eval sources found under {EVAL_SRC}"
    offenders = {
        str(path.relative_to(EVAL_SRC)): hits
        for path in files
        if (hits := _fixture_style_literals(path.read_text(encoding="utf-8")))
    }
    assert not offenders, (
        "eval code builds a fixture-style folder name, which _scratch_snapshot "
        f"cannot see as a leak (tests/cli/eval/conftest.py): {offenders}"
    )
