"""The optional read-only token: loading, and which child gets what (issue 815)."""

from __future__ import annotations

import pytest

from superclaude.cli.issue_watch import generate, github, notice, read_token, repo_init

FAKE = "test-read-token"
REPO = "IronbellyOrg/IronClaude"


@pytest.fixture(autouse=True)
def home(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.delenv(read_token.ENV_VAR, raising=False)
    monkeypatch.delenv("GH_TOKEN", raising=False)
    path = tmp_path / ".config/superclaude" / read_token.TOKEN_FILE_NAME
    path.parent.mkdir(parents=True)
    return path


def test_no_source_gives_no_token_and_changes_no_child(home):
    assert read_token.load() is None
    assert read_token.env_for(None)(["gh", "api", "user"]) is None


def test_the_variable_wins_over_the_file_and_is_stripped(home, monkeypatch):
    home.write_text("test-file-token\n")
    assert read_token.load() == read_token.ReadToken("test-file-token", "file")
    monkeypatch.setenv(read_token.ENV_VAR, f" {FAKE} ")
    assert read_token.load() == read_token.ReadToken(FAKE, "environment")


def test_an_empty_variable_counts_as_unset(home, monkeypatch):
    monkeypatch.setenv(read_token.ENV_VAR, "")
    assert read_token.load() is None


@pytest.mark.parametrize("bad", ["", "   \n", "two words", "a\nb", "bell\x07token"])
def test_a_bad_file_is_refused_without_its_content(home, bad):
    home.write_text(bad)
    with pytest.raises(read_token.TokenError) as caught:
        read_token.load()
    assert str(home) in str(caught.value)
    assert not bad.strip() or bad.strip() not in str(caught.value)


@pytest.mark.parametrize("bad", ["   ", "two words"])
def test_a_bad_variable_is_refused_and_never_falls_back(home, monkeypatch, bad):
    home.write_text(FAKE)
    monkeypatch.setenv(read_token.ENV_VAR, bad)
    with pytest.raises(read_token.TokenError, match=read_token.ENV_VAR):
        read_token.load()


def test_an_unreadable_file_is_refused(home):
    home.mkdir()
    with pytest.raises(read_token.TokenError):
        read_token.load()


def test_a_dangling_link_is_refused(home, tmp_path):
    home.symlink_to(tmp_path / "gone")
    with pytest.raises(read_token.TokenError):
        read_token.load()


def test_the_token_is_not_in_its_repr():
    assert FAKE not in repr(read_token.ReadToken(FAKE, "file"))


READS = [
    github.argv_user(),
    github.argv_discover("t", "me", repo=REPO),
    github.argv_events(1, 1, repo=REPO),
    github.argv_comments(1, 1, repo=REPO),
    github.argv_blockers(1, 1, repo=REPO),
    github.argv_role_holders(REPO, "admin", 1),
    github.argv_reread(1, repo=REPO),
    github.argv_edits(1, repo=REPO),
    github.argv_project_items(1, repo=REPO),
    github.argv_approval_events(1, repo=REPO),
    github.argv_status_events(1, repo=REPO),
    github.argv_approvers_source(REPO, "main", "approvers.json"),
    repo_init.argv_issue_fields("IronbellyOrg"),
    repo_init.argv_label_list(REPO),
    generate.argv_account(),
    generate.argv_projects(REPO),
]
WRITES = [
    notice.argv_post(1, 2, repo=REPO),
    repo_init.argv_label_create(REPO, "issue-watch:trigger"),
]


@pytest.mark.parametrize("argv", READS)
def test_every_read_gets_the_token_and_not_the_variable(monkeypatch, argv):
    monkeypatch.setenv(read_token.ENV_VAR, FAKE)
    env = read_token.env_for(read_token.load())(argv)
    assert env["GH_TOKEN"] == FAKE
    assert read_token.ENV_VAR not in env


@pytest.mark.parametrize(
    "argv", WRITES + [["/x/orca", "repo", "list"], ["git", "-C", "/x", "status"]]
)
def test_writes_and_other_programs_get_neither(monkeypatch, argv):
    monkeypatch.setenv(read_token.ENV_VAR, FAKE)
    env = read_token.env_for(read_token.load())(argv)
    assert "GH_TOKEN" not in env
    assert read_token.ENV_VAR not in env


def test_the_once_child_keeps_the_variable(monkeypatch):
    monkeypatch.setenv(read_token.ENV_VAR, FAKE)
    argv = ["/x/superclaude", "issue-watch", "once", "--config", "/x.json"]
    assert read_token.env_for(read_token.load())(argv) is None
