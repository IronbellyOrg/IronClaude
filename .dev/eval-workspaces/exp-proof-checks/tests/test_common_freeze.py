import json

import common
import pytest

TOOLS = ("python", "pytest", "bash", "jq", "awk", "git", "uv", "claude")
EXTRA = "extra.txt"
HASHED = (*common.SHARED_FILES, "rules/demo.json", EXTRA, "demo/check.py", "demo/sub/plant.txt")


def stand_in(folder, name, body):
    path = folder / name
    path.write_text(f"#!/bin/sh\n{body}\n")
    path.chmod(0o755)


@pytest.fixture(autouse=True)
def tools(tmp_path, monkeypatch):
    """Stand-in programs only, so no test starts a real tool."""
    folder = tmp_path / "bin"
    folder.mkdir()
    for name in TOOLS:
        stand_in(folder, name, f"echo {name} 1.0")
    monkeypatch.setenv("PATH", str(folder))
    return folder


@pytest.fixture
def root(tmp_path):
    for name in HASHED:
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"frozen_extra": [EXTRA]}) if name == "rules/demo.json" else name)
    return tmp_path


def freeze(root, round_=1):
    return common.freeze("demo", round_, root, root)


def verify(root, round_=1):
    return common.verify("demo", round_, root, root)


@pytest.mark.parametrize("name", HASHED)
def test_one_changed_byte_is_named(root, name):
    freeze(root)
    verify(root)
    path = root / name
    path.write_bytes(path.read_bytes() + b" ")
    with pytest.raises(ValueError, match=name):
        verify(root)


@pytest.mark.parametrize("change, name", [("delete", "demo/sub/plant.txt"), ("add", "demo/new.txt")])
def test_a_deleted_or_new_file_is_named(root, change, name):
    freeze(root)
    if change == "delete":
        (root / name).unlink()
    else:
        (root / name).write_text("new")
    with pytest.raises(ValueError, match=name):
        verify(root)


def test_freeze_once_per_round_and_verify_needs_it(root):
    with pytest.raises(ValueError, match="no freeze"):
        verify(root)
    first = freeze(root).read_bytes()
    with pytest.raises(ValueError, match="already"):
        freeze(root)
    assert (root / "frozen" / "demo-1.json").read_bytes() == first
    freeze(root, 2)


@pytest.mark.parametrize("name", [*common.SHARED_FILES, "rules/demo.json", EXTRA])
def test_a_missing_file_stops_the_freeze(root, name):
    (root / name).unlink()
    with pytest.raises(ValueError, match=name):
        freeze(root)
    assert not (root / "frozen").exists()


@pytest.mark.parametrize("keep_folder", [True, False])
def test_no_freeze_without_check_code(root, keep_folder):
    (root / "demo" / "check.py").unlink()
    (root / "demo" / "sub" / "plant.txt").unlink()
    if not keep_folder:
        (root / "demo" / "sub").rmdir()
        (root / "demo").rmdir()
    with pytest.raises(ValueError, match="demo"):
        freeze(root)
    assert not (root / "frozen").exists()


def test_versions_found_absent_and_timed_out(root, tools, monkeypatch):
    (tools / "jq").unlink()
    stand_in(tools, "claude", "exec /bin/sleep 5")
    monkeypatch.setattr(common, "TOOL_TIMEOUT", 0.2)
    versions = json.loads(freeze(root).read_text())["versions"]
    assert versions["git"] == "git 1.0"
    assert (versions["jq"], versions["claude"]) == ("absent", "timeout")
    assert set(versions) == set(TOOLS)


def test_a_broken_or_redirected_rule_file_is_named(root):
    freeze(root)
    for text in ("[not json", json.dumps({"frozen_extra": ["other.txt"]})):
        (root / "rules" / "demo.json").write_text(text)
        with pytest.raises(ValueError, match="rules/demo.json"):
            verify(root)


def test_the_only_check_file_is_named_when_deleted(root):
    (root / "demo" / "sub" / "plant.txt").unlink()
    freeze(root)
    (root / "demo" / "check.py").unlink()
    with pytest.raises(ValueError, match="demo/check.py"):
        verify(root)
