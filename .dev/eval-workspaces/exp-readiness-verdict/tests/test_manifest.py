import json

import manifest
import pytest


@pytest.fixture
def root(tmp_path):
    (tmp_path / "plan.md").write_text("rules\n", encoding="utf-8")
    return tmp_path


def run(root, *args):
    return manifest.main(list(args), root=root)


def test_write_then_check_passes(root):
    assert run(root, "write", "plan.md") == 0
    assert run(root, "check") == 0


def test_one_byte_change_fails_and_names_the_file(root, capsys):
    run(root, "write", "plan.md")
    (root / "plan.md").write_text("rulez\n", encoding="utf-8")
    assert run(root, "check") != 0
    assert "plan.md" in capsys.readouterr().out


def test_missing_listed_file_fails_and_names_it(root, capsys):
    run(root, "write", "plan.md")
    (root / "plan.md").unlink()
    assert run(root, "check") != 0
    assert "plan.md" in capsys.readouterr().out


def test_missing_freeze_file_fails(root):
    assert run(root, "check") != 0


@pytest.mark.parametrize("text", ["{}", '{"files": {}}', "not json", "[]"])
def test_empty_or_broken_freeze_file_fails(root, text):
    (root / "freeze.json").write_text(text, encoding="utf-8")
    assert run(root, "check") != 0


def test_write_refuses_a_missing_file_and_records_nothing(root):
    assert run(root, "write", "plan.md", "gone.md") != 0
    assert not (root / "freeze.json").exists()


@pytest.mark.parametrize("name", ["../plan.md", "{root}/plan.md"])
def test_write_refuses_a_name_outside_the_folder(root, name):
    assert run(root, "write", name.format(root=root)) != 0
    assert not (root / "freeze.json").exists()


def test_write_refuses_a_symlink_that_leaves_the_folder(tmp_path):
    (tmp_path / "plan.md").write_text("outside\n", encoding="utf-8")
    root = tmp_path / "root"
    root.mkdir()
    (root / "link").symlink_to(tmp_path)
    assert run(root, "write", "link/plan.md") != 0
    assert not (root / "freeze.json").exists()


def test_record_holds_relative_paths(root):
    run(root, "write", "plan.md")
    record = json.loads((root / "freeze.json").read_text(encoding="utf-8"))
    assert list(record["files"]) == ["plan.md"]
