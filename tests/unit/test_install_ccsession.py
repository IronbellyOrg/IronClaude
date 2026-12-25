"""Isolated tests for native ccsession wiring."""

import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

from superclaude.cli.install_ccsession import wire_ccsession


@pytest.fixture(autouse=True)
def _no_ccsession_permission_env(monkeypatch, tmp_path):
    """Keep the developer's shell out of every ccsession run in this file.

    The install step (``ccsession --migrate-names``) and the symlink tests run
    ccsession with the inherited environment, and ccsession exits 2 on a bad
    CCSESSION_PERMISSIONS (and CC_CLAUDE_FLAGS would change its launch flags).
    """
    monkeypatch.delenv("CCSESSION_PERMISSIONS", raising=False)
    monkeypatch.delenv("CC_CLAUDE_FLAGS", raising=False)
    # The retention step reads the machine's managed settings; use an empty folder.
    monkeypatch.setenv("CCSESSION_MANAGED_SETTINGS_DIR", str(tmp_path / "no-managed"))


@pytest.fixture
def home(tmp_path):
    skill = tmp_path / ".claude/skills/ccsession-tag"
    (skill / "hooks").mkdir(parents=True)
    source = (
        Path(__file__).resolve().parents[2] / "src/superclaude/skills/ccsession-tag"
    )
    for name in (
        "ccsession",
        "ccsession-orca",
        "hooks/session-start.sh",
        "hooks/session-name.sh",
        "ccsession.env.example",
        "install.sh",
    ):
        shutil.copyfile(source / name, skill / name)
    return tmp_path


def test_wire_creates_symlink_and_env(home):
    ok, msg = wire_ccsession(home)
    assert ok, msg
    skill = home / ".claude/skills/ccsession-tag"
    dest = home / ".local/bin/ccsession"
    env = home / ".claude/ccsession.env"
    assert dest.is_symlink() and dest.resolve() == (skill / "ccsession").resolve()
    orca = home / ".local/bin/ccsession-orca"
    assert orca.is_symlink() and orca.resolve() == (skill / "ccsession-orca").resolve()
    assert (skill / "ccsession-orca").stat().st_mode & 0o111
    assert env.read_bytes() == (skill / "ccsession.env.example").read_bytes()
    assert env.stat().st_mode & 0o777 == 0o600
    assert (skill / "ccsession").stat().st_mode & 0o111
    assert (skill / "hooks/session-start.sh").stat().st_mode & 0o111
    assert (skill / "hooks/session-name.sh").stat().st_mode & 0o111
    assert not (home / ".claude/settings.json").exists()


def test_wire_moves_names_saved_per_folder_into_the_repo_list(home, tmp_path):
    # Install copies names that older versions saved per folder into the
    # repo's list, in the home being installed, never the caller's own home.
    repo = tmp_path / "repo"
    repo.mkdir()
    git_env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    for args in (("init", "-q"), ("remote", "add", "origin", "git@host:Org/R.git")):
        subprocess.run(["git", *args], cwd=repo, env=git_env, check=True)
    old = home / ".claude/projects" / str(repo).replace("/", "-") / "topics"
    old.mkdir(parents=True)
    (old / ".cwd").write_text(f"{repo}\n")
    (old / "notes.txt").write_text("sid-notes\n")
    ok, msg = wire_ccsession(home)
    assert ok, msg
    moved = home / ".claude/projects/host-Org-R/topics/notes.txt"
    assert moved.read_text() == "sid-notes\n"
    assert (old / "notes.txt").exists()


def test_wire_never_asks_an_older_ccsession_to_move_names(home):
    # A plain install can keep an older skill; its ccsession would read
    # --migrate-names as a launch and start claude.
    wrapper = home / ".claude/skills/ccsession-tag/ccsession"
    marker = home / "launched"
    wrapper.write_text(f'#!/bin/sh\necho "$@" > "{marker}"\n')
    ok, msg = wire_ccsession(home)
    assert ok, msg
    assert not marker.exists()


def test_wire_older_skill_without_orca_wrapper_still_succeeds(home):
    # A plain `superclaude install` keeps an existing skill, which may predate
    # ccsession-orca; ccsession must still be wired and the install must pass.
    (home / ".claude/skills/ccsession-tag/ccsession-orca").unlink()
    ok, msg = wire_ccsession(home)
    assert ok, msg
    assert "superclaude update" in msg
    assert (home / ".local/bin/ccsession").is_symlink()
    assert not (home / ".local/bin/ccsession-orca").exists()


def test_wire_gives_an_older_skill_the_rename_hook(home):
    # The UserPromptSubmit and SessionEnd hooks are registered even when a plain
    # install keeps an older skill; their script must then exist.
    hook = home / ".claude/skills/ccsession-tag/hooks/session-name.sh"
    hook.unlink()
    ok, msg = wire_ccsession(home)
    assert ok, msg
    source = Path(__file__).resolve().parents[2] / (
        "src/superclaude/skills/ccsession-tag/hooks/session-name.sh"
    )
    assert hook.read_bytes() == source.read_bytes()
    assert hook.stat().st_mode & 0o111


def test_wire_leaves_existing_env_and_settings(home):
    env = home / ".claude/ccsession.env"
    env.write_bytes(b"secret-token")
    env.chmod(0o640)
    settings = home / ".claude/settings.json"
    settings.write_bytes(b"private settings")
    assert wire_ccsession(home)[0]
    assert wire_ccsession(home)[0]
    assert env.read_bytes() == b"secret-token"
    assert env.stat().st_mode & 0o777 == 0o640
    assert settings.read_bytes() == b"private settings"
    assert b"secret-token" not in wire_ccsession(home)[1].encode()


@pytest.mark.parametrize(
    "script", ["ccsession", "ccsession-orca", "hooks/session-start.sh"]
)
def test_symlinked_script_cannot_expose_existing_env(home, script):
    env = home / ".claude/ccsession.env"
    env.write_bytes(b"private-token")
    env.chmod(0o600)
    target = home / ".claude/skills/ccsession-tag" / script
    target.unlink()
    target.symlink_to(env)

    ok, _ = wire_ccsession(home)
    assert not ok
    assert env.read_bytes() == b"private-token"
    assert env.stat().st_mode & 0o777 == 0o600


@pytest.mark.parametrize("component", ["skill", "hooks"])
def test_symlinked_skill_directory_cannot_chmod_external_file(home, component):
    skill = home / ".claude/skills/ccsession-tag"
    path = skill if component == "skill" else skill / "hooks"
    moved = home / f"external-{component}"
    path.rename(moved)
    path.symlink_to(moved, target_is_directory=True)
    external = moved / ("ccsession" if component == "skill" else "session-start.sh")
    mode = external.stat().st_mode & 0o777

    assert wire_ccsession(home)[0] is False
    assert external.stat().st_mode & 0o777 == mode


def test_wire_rejects_existing_env_directory(home):
    env = home / ".claude/ccsession.env"
    env.mkdir()
    ok, message = wire_ccsession(home)
    assert not ok and "not a file" in message
    assert env.is_dir()


def test_failed_env_copy_leaves_no_partial_seed(home, monkeypatch):
    env = home / ".claude/ccsession.env"

    def fail_after_partial_write(source, target):
        target.write(b"partial")
        raise OSError("interrupted copy")

    with monkeypatch.context() as patch:
        patch.setattr(shutil, "copyfileobj", fail_after_partial_write)
        ok, message = wire_ccsession(home)
    assert not ok and "interrupted copy" in message
    assert not env.exists()
    assert not list(env.parent.glob(".ccsession-env-*"))

    assert wire_ccsession(home)[0]
    assert (
        env.read_bytes()
        == (home / ".claude/skills/ccsession-tag/ccsession.env.example").read_bytes()
    )
    assert env.stat().st_mode & 0o777 == 0o600


@pytest.mark.parametrize("name", ["ccsession", "ccsession-orca"])
@pytest.mark.parametrize("kind", ["file", "foreign_symlink"])
def test_wire_refuses_unmanaged_binary(home, kind, name):
    dest = home / ".local/bin" / name
    other = home / ".local/bin" / ({"ccsession", "ccsession-orca"} - {name}).pop()
    dest.parent.mkdir(parents=True)
    if kind == "file":
        dest.write_text("my binary")
    else:
        dest.symlink_to(home / "someone-else")
    original = dest.readlink() if dest.is_symlink() else dest.read_bytes()
    ok, msg = wire_ccsession(home)
    assert ok and "warning" in msg.lower()
    assert (dest.readlink() if dest.is_symlink() else dest.read_bytes()) == original
    # The other launcher is still linked.
    skill = home / ".claude/skills/ccsession-tag"
    assert other.resolve() == (skill / other.name).resolve()
    assert (home / ".claude/ccsession.env").exists()


def test_wire_refreshes_managed_relative_symlink(home):
    dest = home / ".local/bin/ccsession"
    dest.parent.mkdir(parents=True)
    dest.symlink_to(
        Path(
            os.path.relpath(
                home / ".claude/skills/ccsession-tag/ccsession", dest.parent
            )
        )
    )
    ok, msg = wire_ccsession(home)
    assert ok, msg
    assert dest.readlink() == home / ".claude/skills/ccsession-tag/ccsession"


def test_wire_fails_if_skill_or_example_missing(home):
    example = home / ".claude/skills/ccsession-tag/ccsession.env.example"
    example.unlink()
    assert wire_ccsession(home)[0] is False
    assert not (home / ".local/bin/ccsession").exists()
    assert wire_ccsession(home / "no-skill")[0] is False


def test_wire_symlink_runs_help(home):
    ok, msg = wire_ccsession(home)
    assert ok, msg
    result = subprocess.run(
        [str(home / ".local/bin/ccsession"), "--help"],
        env={
            **os.environ,
            "HOME": str(home),
            "PATH": str(home / ".local/bin") + os.pathsep + os.environ["PATH"],
        },
        capture_output=True,
        text=True,
        check=True,
    )
    assert "ccsession --help" in result.stdout


def test_fallback_after_native_does_not_duplicate_hook(home):
    assert wire_ccsession(home)[0]
    settings = home / ".claude/settings.json"
    canonical = "~/.claude/skills/ccsession-tag/hooks/session-start.sh"
    name_hook = [
        {
            "hooks": [
                {
                    "type": "command",
                    "command": "~/.claude/skills/ccsession-tag/hooks/session-name.sh",
                }
            ]
        }
    ]
    settings.write_text(
        json.dumps(
            {
                "hooks": {
                    "SessionStart": [
                        {
                            "matcher": "startup|resume",
                            "hooks": [{"type": "command", "command": canonical}],
                        }
                    ],
                    "UserPromptSubmit": name_hook,
                    "SessionEnd": name_hook,
                }
            }
        )
    )
    original = settings.read_bytes()
    script = home / ".claude/skills/ccsession-tag/install.sh"
    for _ in range(2):
        subprocess.run(
            ["bash", str(script)],
            env={**os.environ, "HOME": str(home)},
            check=True,
            capture_output=True,
        )
    assert settings.read_bytes() == original
    assert not settings.with_suffix(".json.bak").exists()


def test_fallback_does_not_claim_user_hook_mentioning_script(home):
    # install.sh writes the settings file through the installed retention.py.
    source = (
        Path(__file__).resolve().parents[2] / "src/superclaude/skills/ccsession-tag"
    )
    shutil.copyfile(
        source / "retention.py", home / ".claude/skills/ccsession-tag/retention.py"
    )
    settings = home / ".claude/settings.json"
    hook = home / ".claude/skills/ccsession-tag/hooks/session-start.sh"
    user_command = f'notify --about "{hook}"'
    settings.write_text(
        json.dumps(
            {
                "hooks": {
                    "SessionStart": [
                        {"hooks": [{"type": "command", "command": user_command}]}
                    ]
                }
            }
        )
    )
    script = home / ".claude/skills/ccsession-tag/install.sh"
    subprocess.run(
        ["bash", str(script)],
        env={**os.environ, "HOME": str(home)},
        check=True,
        capture_output=True,
    )
    commands = [
        entry["command"]
        for group in json.loads(settings.read_text())["hooks"]["SessionStart"]
        for entry in group["hooks"]
    ]
    assert commands == [user_command, f'bash "{hook}"']


@pytest.mark.parametrize(
    "before, after",
    [(None, 90), (30, 90), (89, 90), (90, 90), (365, 365), (3650, 3650)],
)
def test_wire_sets_session_retention_only_when_absent_or_lower(home, before, after):
    # Claude Code deletes a conversation 30 days after its last change and has
    # no exemption for a named one: install raises the user's cleanupPeriodDays.
    source = (
        Path(__file__).resolve().parents[2] / "src/superclaude/skills/ccsession-tag"
    )
    shutil.copyfile(
        source / "retention.py", home / ".claude/skills/ccsession-tag/retention.py"
    )
    settings = home / ".claude/settings.json"
    if before is not None:
        settings.write_text(json.dumps({"cleanupPeriodDays": before, "theme": "dark"}))
    ok, msg = wire_ccsession(home)
    assert ok, msg
    saved = json.loads(settings.read_text())
    assert saved["cleanupPeriodDays"] == after
    if before is not None:
        assert saved["theme"] == "dark"


def test_wire_leaves_user_retention_alone_where_managed_settings_win(home, monkeypatch):
    source = (
        Path(__file__).resolve().parents[2] / "src/superclaude/skills/ccsession-tag"
    )
    shutil.copyfile(
        source / "retention.py", home / ".claude/skills/ccsession-tag/retention.py"
    )
    managed = home / "managed"
    managed.mkdir()
    (managed / "managed-settings.json").write_text('{"cleanupPeriodDays": 90}')
    monkeypatch.setenv("CCSESSION_MANAGED_SETTINGS_DIR", str(managed))
    ok, msg = wire_ccsession(home)
    assert ok, msg
    assert not (home / ".claude/settings.json").exists()


def _with_retention(home):
    source = (
        Path(__file__).resolve().parents[2] / "src/superclaude/skills/ccsession-tag"
    )
    shutil.copyfile(
        source / "retention.py", home / ".claude/skills/ccsession-tag/retention.py"
    )


def test_wire_reports_when_managed_settings_keep_retention_short(home, monkeypatch):
    # The value in force cannot be raised from ~/.claude/settings.json, so the
    # install says so instead of hiding it.
    _with_retention(home)
    managed = home / "managed"
    managed.mkdir()
    (managed / "managed-settings.json").write_text('{"cleanupPeriodDays": 60}')
    monkeypatch.setenv("CCSESSION_MANAGED_SETTINGS_DIR", str(managed))
    ok, msg = wire_ccsession(home)
    assert ok and "warning" in msg.lower()
    assert "managed settings file" in msg and "cannot override" in msg


def test_wire_reports_a_settings_file_it_cannot_use(home):
    _with_retention(home)
    settings = home / ".claude/settings.json"
    settings.write_text("{ not json")
    ok, msg = wire_ccsession(home)
    assert ok and "warning" in msg.lower() and "not valid JSON" in msg
    assert settings.read_text() == "{ not json"


def test_wire_stays_quiet_when_retention_is_raised(home):
    _with_retention(home)
    ok, msg = wire_ccsession(home)
    assert ok and "warning" not in msg.lower()


@pytest.mark.parametrize("days", [90, 365])
def test_wire_stays_quiet_when_managed_retention_is_long_enough(
    home, monkeypatch, days
):
    # A managed value of 90 days or more already keeps sessions long enough.
    _with_retention(home)
    managed = home / "managed"
    managed.mkdir()
    (managed / "managed-settings.json").write_text('{"cleanupPeriodDays": %d}' % days)
    monkeypatch.setenv("CCSESSION_MANAGED_SETTINGS_DIR", str(managed))
    ok, msg = wire_ccsession(home)
    assert ok and "warning" not in msg.lower()
    assert not (home / ".claude/settings.json").exists()
