"""T3: the branch roles file and its reader (issue 1268)."""

import shutil
import subprocess
from pathlib import Path

import pytest

from superclaude.cli.branch_roles import BRANCH_NAME, ROLES_FILE, roles

_REPO = Path(__file__).resolve().parents[2]
_KEYS = {"development", "staging", "release"}


def _shell(root, key):
    """The shell read the docs name: git config -f <file> --get roles.<key>."""
    cmd = ["git", "config", "-f", str(root / ROLES_FILE), "--get", f"roles.{key}"]
    return subprocess.run(cmd, capture_output=True, text=True, check=False)


def _write(root, text):
    (root / ".github").mkdir(exist_ok=True)
    (root / ROLES_FILE).write_text(text)
    return root


def test_real_file_has_exactly_the_three_roles():
    found = roles(_REPO)
    assert set(found) == _KEYS
    assert all(BRANCH_NAME.fullmatch(value) for value in found.values())


@pytest.mark.parametrize("key", sorted(_KEYS))
def test_reader_and_shell_read_the_same_value(key):
    shell = _shell(_REPO, key)
    assert shell.returncode == 0
    assert shell.stdout.strip() == roles(_REPO)[key]


def test_rename_drill(tmp_path):
    (tmp_path / ".github").mkdir()
    shutil.copy(_REPO / ROLES_FILE, tmp_path / ROLES_FILE)
    text = (tmp_path / ROLES_FILE).read_text()
    old = roles(_REPO)["development"]
    (tmp_path / ROLES_FILE).write_text(
        text.replace(f"development = {old}", "development = trunk")
    )
    assert roles(tmp_path)["development"] == "trunk"
    assert _shell(tmp_path, "development").stdout.strip() == "trunk"


@pytest.mark.parametrize(
    ("text", "required"),
    [
        (None, ()),
        ("# no section here\n", ()),
        ("[roles]\n\tdevelopment = a\n\tdevelopment = b\n", ()),
        ("[roles]\n\tdevelopment = not a branch\n", ()),
        ("[roles]\n\tdevelopment = a\n", ("staging",)),
    ],
    ids=["missing-file", "no-section", "duplicate-key", "bad-value", "absent-key"],
)
def test_bad_file_raises_one_value_error(tmp_path, text, required):
    if text is not None:
        _write(tmp_path, text)
    with pytest.raises(ValueError, match="branch-roles.conf"):
        roles(tmp_path, *required)


def test_shell_exits_1_for_a_missing_file_and_a_missing_key(tmp_path):
    assert _shell(tmp_path, "development").returncode == 1
    _write(tmp_path, "[roles]\n\tdevelopment = a\n")
    assert _shell(tmp_path, "staging").returncode == 1
