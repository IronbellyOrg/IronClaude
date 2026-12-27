import sys

import common
import proof
import pytest

MODULES = ("weaker_tests", "weaker_tests.check")
VERIFIED = ("run", "read", "score", "report")


@pytest.fixture
def root(tmp_path, monkeypatch):
    (tmp_path / "bin").mkdir()
    for name in common.TOOLS:
        (tmp_path / "bin" / name).write_text("#!/bin/sh\necho 1\n")
        (tmp_path / "bin" / name).chmod(0o755)
    monkeypatch.setenv("PATH", str(tmp_path / "bin"))
    monkeypatch.setattr(sys, "path", list(sys.path))
    for name in (*common.SHARED_FILES, "rules/weaker_tests.json", "weaker_tests/__init__.py", "weaker_tests/check.py"):
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("{}" if name.endswith("json") else "")
    yield tmp_path
    for name in MODULES:
        sys.modules.pop(name, None)


def call(command, root, *extra):
    return proof.main([command, "--check", "weaker_tests", *(extra or ("--round", "1"))], root)


def test_the_check_list_and_an_unknown_name():
    assert proof.CHECKS == {n: f"{n}.check" for n in ("weaker_tests", "hook_replay", "fix_removed", "repro_first")}
    assert not set(MODULES) & set(sys.modules)
    with pytest.raises(SystemExit):
        proof.main(["prepare", "--check", "other"])


@pytest.mark.parametrize("command", VERIFIED)
def test_nothing_is_imported_unless_the_frozen_files_match(root, capsys, command):
    assert call(command, root / "empty") == 1
    assert "weaker_tests.check" in capsys.readouterr().err
    assert call(command, root) == 1
    assert "no freeze" in capsys.readouterr().err
    assert call("freeze", root) == 0 and (root / "frozen" / "weaker_tests-1.json").is_file()
    (root / "weaker_tests" / "check.py").write_text(" ")
    assert call(command, root) == 1
    assert "weaker_tests/check.py" in capsys.readouterr().err
    assert not set(MODULES) & set(sys.modules)
    (root / "weaker_tests" / "check.py").write_text("")
    capsys.readouterr()
    assert call(command, root) == 1
    out, err = capsys.readouterr()
    assert "weaker_tests.check" in sys.modules and "not written" in err and not out


@pytest.mark.parametrize("command", ["prepare", "pilot"])
def test_a_step_without_code_fails_by_name(root, capsys, command):
    assert call(command, root) == 1
    out, err = capsys.readouterr()
    assert f"the {command} step" in err and not out


@pytest.mark.parametrize("command", ["freeze", *VERIFIED])
def test_a_round_is_required(root, command):
    with pytest.raises(SystemExit):
        proof.main([command, "--check", "weaker_tests"], root)
