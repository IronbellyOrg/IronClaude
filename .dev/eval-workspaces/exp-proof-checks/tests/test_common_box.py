import subprocess

import common
import pytest


def test_box_holds_an_empty_home_and_goes_away():
    with common.box() as folder:
        assert (folder / "HOME").is_dir() and not list((folder / "HOME").iterdir())
    assert not folder.exists()
    with pytest.raises(RuntimeError), common.box() as folder:
        raise RuntimeError
    assert not folder.exists()


@pytest.fixture
def repo(tmp_path):
    def git(*args):
        base = ["git", "-C", str(tmp_path), "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                "-c", "core.hooksPath=/dev/null", "-c", "commit.gpgsign=false"]
        done = subprocess.run([*base, *args], check=True, capture_output=True, text=True, env=common.git_env())
        return done.stdout.strip()

    git("init", "-q")
    (tmp_path / "folder").mkdir()
    for text in ("old\n", "new\n"):
        (tmp_path / "folder" / "a.txt").write_text(text)
        git("add", "folder/a.txt")
        git("commit", "-q", "-m", "step")
    return tmp_path, git("rev-parse", "HEAD~1")


def test_git_show_returns_the_earlier_bytes(repo):
    path, first = repo
    assert common.git_show(first, "folder/a.txt", path) == b"old\n"


def test_git_show_ignores_inherited_git_settings(repo, monkeypatch, tmp_path_factory):
    path, first = repo
    monkeypatch.setenv("GIT_DIR", str(tmp_path_factory.mktemp("decoy")))
    assert common.git_show(first, "folder/a.txt", path) == b"old\n"


@pytest.mark.parametrize("commit, name", [
    (None, "folder/missing.txt"), (None, "folder"), ("", "folder/a.txt"),
    ("-x", "folder/a.txt"), (None, "-x"),
])
def test_git_show_fails_loudly(repo, commit, name):
    path, first = repo
    with pytest.raises(ValueError, match=name):
        common.git_show(first if commit is None else commit, name, path)
