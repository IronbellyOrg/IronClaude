"""The hardcoded-secrets hook checks every staged text file (issue 1788)."""

import shlex
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
# Built from parts so that no scanner matches this source file.
FAKE_KEY = "sk_" + "live_" + "a" * 24


@pytest.fixture(scope="module")
def hook():
    config = yaml.safe_load((ROOT / ".pre-commit-config.yaml").read_text())
    return next(
        h
        for repo in config["repos"]
        for h in repo["hooks"]
        if h.get("name") == "Check for hardcoded secrets"
    )


def run(hook, cwd, *files):
    command = shlex.split(hook["entry"]) + [str(f) for f in files]
    return subprocess.run(command, cwd=cwd, capture_output=True).returncode


def write(folder, name, text):
    path = folder / name
    path.write_text(text, encoding="utf-8")
    return path


def test_key_in_the_first_of_several_files_is_refused(hook, tmp_path):
    first = write(tmp_path, "a.py", f"KEY = '{FAKE_KEY}'\n")
    other = write(tmp_path, "b.py", "x = 1\n")
    assert run(hook, tmp_path, first, other) == 1


def test_key_in_the_only_file_is_refused(hook, tmp_path):
    assert run(hook, tmp_path, write(tmp_path, "a.env", FAKE_KEY)) == 1


def test_clean_files_pass(hook, tmp_path):
    assert run(hook, tmp_path, write(tmp_path, "a.py", "x = 1\n")) == 0


def test_no_file_argument_does_not_scan_the_working_directory(hook, tmp_path):
    write(tmp_path, "leftover.py", FAKE_KEY)
    assert run(hook, tmp_path) == 0


def test_every_text_file_type_is_selected(hook):
    assert hook["types"] == ["text"]
