"""``scripts/ci_selection.py inventory`` (issue 1420, Task 7)."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "ci_selection.py"

PYPROJECT = """\
[project]
name = "tiny"

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
addopts = ["-v"]
"""


def _tree(tmp_path: Path) -> tuple[Path, Path]:
    root = tmp_path / "repo"
    (root / "tests" / "sub").mkdir(parents=True)
    (root / "tests" / ".hidden").mkdir()
    (root / "pyproject.toml").write_text(PYPROJECT, encoding="utf-8")
    for name in (
        "tests/test_a.py",
        "tests/sub/test_b.py",
        "tests/test_excluded.py",
        "tests/.hidden/test_h.py",
    ):
        (root / name).write_text("def test_x():\n    pass\n", encoding="utf-8")
    (root / "tests" / "helper.py").write_text(
        "X = 1\n", encoding="utf-8"
    )  # name does not match
    lane_file = tmp_path / "lanes.yaml"
    lane_file.write_text(
        yaml.safe_dump(
            {
                "exclusions": [
                    {"path": "tests/test_excluded.py", "kind": "serial-only"},
                    {"path": "tests/gone/test_missing.py", "kind": "ignore-everywhere"},
                ],
                "shards": None,
                "lanes": [],
            }
        ),
        encoding="utf-8",
    )
    return root, lane_file


def test_a_temporary_tree_with_an_excluded_file_a_missing_path_and_a_non_matching_name(
    cli, tmp_path
):
    root, lane_file = _tree(tmp_path)
    files, notes = cli.inventory(root, lane_file)
    assert files == [
        "tests/sub/test_b.py",
        "tests/test_a.py",
    ]  # sorted; helper.py and hidden dirs skipped
    assert notes == [
        f"warning: exclusion path tests/gone/test_missing.py does not exist under {root}"
    ]


def test_the_pytest_settings_are_read_without_tomllib(cli, tmp_path):
    root, _ = _tree(tmp_path)
    assert cli.read_pytest_settings(root) == (["tests"], ["test_*.py"])


def test_a_missing_pyproject_is_an_unreadable_input(cli, tmp_path):
    with pytest.raises(cli.InputError, match="pyproject.toml"):
        cli.read_pytest_settings(tmp_path)


def _run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        timeout=120,
    )


def test_the_real_inventory_is_sorted_has_the_swarm_files_and_omits_the_serial_file():
    result = _run("inventory")
    assert result.returncode == 0, result.stderr
    files = result.stdout.splitlines()
    assert files == sorted(files)
    assert any(path.startswith("tests/swarm/") for path in files)
    assert "tests/cli/test_verify_sync_hooks.py" not in files
    assert "tests/ci_support/test_selection_inventory.py" in files


def test_json_output_has_the_files_and_the_warnings():
    result = _run("inventory", "--json")
    body = json.loads(result.stdout)
    assert body["files"] == _run("inventory").stdout.splitlines()
    assert body["warnings"] == [
        "warning: exclusion path tests/sprint/test_property_based.py does not exist under "
        + str(REPO_ROOT)
    ]
