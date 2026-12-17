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


def _ref_ok(name):
    cmd = ["git", "check-ref-format", "--branch", name]
    return subprocess.run(cmd, capture_output=True, check=False).returncode == 0


def test_default_section_is_an_ordinary_section(tmp_path):
    _write(tmp_path, "[DEFAULT]\n\tstaging = stage\n[roles]\n\tdevelopment = main\n")
    assert roles(tmp_path) == {"development": "main"}
    with pytest.raises(ValueError, match="roles.staging is missing"):
        roles(tmp_path, "staging")
    assert _shell(tmp_path, "staging").returncode == 1


@pytest.mark.parametrize(
    "name",
    ["release..candidate", "release.", "a/.b", "x.lock", "a//b", "a/", "a.lock/b"],
)
def test_names_git_rejects_are_rejected(tmp_path, name):
    assert not _ref_ok(name)
    _write(tmp_path, f"[roles]\n\tdevelopment = {name}\n")
    with pytest.raises(ValueError, match="plain branch name"):
        roles(tmp_path)


@pytest.mark.parametrize("name", ["release/1.2", "a.b", "feature/x-y_z", "x.locked"])
def test_names_git_accepts_are_accepted(tmp_path, name):
    assert _ref_ok(name)
    _write(tmp_path, f"[roles]\n\tdevelopment = {name}\n")
    assert roles(tmp_path) == {"development": name}


@pytest.mark.parametrize(
    "value",
    [
        '"integration"',
        "integration # c",
        "integration; c",
        "integration#c",
        '"integration"#c',
        'integ"ration"',
    ],
)
def test_quotes_and_inline_comments_agree_with_git(tmp_path, value):
    _write(tmp_path, f"[roles]\n\tdevelopment = {value}\n")
    shell = _shell(tmp_path, "development").stdout.strip()
    assert roles(tmp_path)["development"] == shell == "integration"


@pytest.mark.parametrize("value", ['"integration', '"a b"'])
def test_unbalanced_or_spaced_quote_is_rejected(tmp_path, value):
    _write(tmp_path, f"[roles]\n\tdevelopment = {value}\n")
    with pytest.raises(ValueError, match="plain branch name"):
        roles(tmp_path)


# The pre-push hook keeps its own copy of the branch-name pattern (issue 1388, CR-09): the pattern of
# branch_roles.py must equal it in the source hook and in its plugin copy.
_HOOK_PATHS = (
    "src/superclaude/hooks/scripts/launch-level-pre-push.sh",
    "plugins/superclaude/hooks/scripts/launch-level-pre-push.sh",
)


def _hook_pattern(hook_text):
    """The value of L2_RE_BR in the text of a pre-push hook."""
    line = next(ln for ln in hook_text.splitlines() if ln.startswith("L2_RE_BR="))
    return line.split("=", 1)[1].strip().strip("'")


@pytest.mark.parametrize("hook", _HOOK_PATHS)
def test_the_hook_pattern_equals_the_roles_reader_pattern(hook):
    text = (_REPO / hook).read_text(encoding="utf-8")
    assert _hook_pattern(text) == BRANCH_NAME.pattern


def test_a_hook_copy_with_a_changed_pattern_does_not_match():
    text = (_REPO / _HOOK_PATHS[0]).read_text(encoding="utf-8")
    changed = text.replace("{0,254}", "{0,63}", 1)
    assert changed != text
    assert _hook_pattern(changed) != BRANCH_NAME.pattern
