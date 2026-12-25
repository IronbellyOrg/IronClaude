"""Safety tests for the settings.json writers and the hook-script copy.

Three writers back up and rewrite ``settings.json``: the hook step, the user
setup steps, and the retention script of the ccsession skill. These tests pin
what a person keeps: every backup, the file's permission bits, a linked file
staying a link, and a linked hook script's content.

Every test works under pytest's ``tmp_path``: ``HOME`` and ``CLAUDE_CONFIG_DIR``
point there before the code under test is imported, and every call passes its
path explicitly. Nothing uses the network.
"""

from __future__ import annotations

import importlib
import importlib.util
import json
import os
import shutil
import stat
import sys
import time
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace

import pytest

RETENTION_SCRIPT = (
    Path(__file__).resolve().parents[2]
    / "src"
    / "superclaude"
    / "skills"
    / "ccsession-tag"
    / "retention.py"
)
STAMP = "20260102T030405Z"
ORIGINAL = b'{"keep": 1}\n'
SHIPPED = "#!/usr/bin/env bash\nexit 0\n"
REAL_COPY2 = shutil.copy2


class _FrozenDatetime:
    """Stand-in for ``datetime`` in a module that builds a backup name."""

    @staticmethod
    def now(tz=None):
        return datetime(2026, 1, 2, 3, 4, 5, tzinfo=tz)


@pytest.fixture(autouse=True)
def home(tmp_path, monkeypatch):
    """A temporary home; nothing in these tests may reach the real one."""
    home = tmp_path / "home"
    (home / ".claude").mkdir(parents=True)
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(home / ".claude"))
    return home


@pytest.fixture
def mods(home):
    """The modules under test, imported only after the temporary home is set."""
    return SimpleNamespace(
        hooks=importlib.import_module("superclaude.cli.install_hooks"),
        setup=importlib.import_module("superclaude.cli.install_user_setup"),
        keep=importlib.import_module("superclaude.cli.install_keep"),
    )


@pytest.fixture
def settings(home):
    path = home / ".claude" / "settings.json"
    path.write_bytes(ORIGINAL)
    return path


@pytest.fixture
def shipped(tmp_path, monkeypatch, mods):
    """A small stand-in for the shipped hooks; returns its scripts folder."""
    hooks_pkg = tmp_path / "pkg" / "hooks"
    scripts = hooks_pkg / "scripts"
    legacy = tmp_path / "pkg" / "scripts"
    scripts.mkdir(parents=True)
    legacy.mkdir(parents=True)
    registration = {
        "matcher": "Edit|Write",
        "hooks": [
            {"type": "command", "command": "~/.claude/hooks/freshness-pre-edit.sh"}
        ],
    }
    (hooks_pkg / "hooks.json").write_text(
        json.dumps({"hooks": {"PreToolUse": [registration]}}), encoding="utf-8"
    )
    for name in mods.hooks._FRESHNESS_SCRIPTS:
        (scripts / name).write_text(SHIPPED, encoding="utf-8")
    (legacy / "session-init.sh").write_text(SHIPPED, encoding="utf-8")
    monkeypatch.setattr(
        mods.hooks, "_get_hooks_source", lambda: hooks_pkg / "hooks.json"
    )
    monkeypatch.setattr(mods.hooks, "_get_hooks_scripts_source", lambda: scripts)
    monkeypatch.setattr(mods.hooks, "_get_legacy_scripts_source", lambda: legacy)
    monkeypatch.setattr(mods.hooks, "_get_hooks_source_root", lambda: hooks_pkg)
    return scripts


@pytest.fixture
def retention():
    """The retention script, loaded from its file as the installer runs it."""
    spec = importlib.util.spec_from_file_location(
        "retention_under_test", RETENTION_SCRIPT
    )
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def frozen(monkeypatch, mods, retention):
    """Freeze the clock in every module that builds a backup name."""
    # raising=False: the hook module stops importing datetime once it takes its
    # backup name from install_keep.
    monkeypatch.setattr(mods.hooks, "datetime", _FrozenDatetime, raising=False)
    monkeypatch.setattr(mods.keep, "datetime", _FrozenDatetime)
    monkeypatch.setattr(
        retention,
        "time",
        SimpleNamespace(
            strftime=time.strftime,
            gmtime=lambda *args: time.struct_time((2026, 1, 2, 3, 4, 5, 4, 2, 0)),
        ),
    )


def _backups(settings: Path) -> list[str]:
    return sorted(p.name for p in settings.parent.glob(settings.name + ".bak.*"))


def _mode(path: Path) -> int:
    return stat.S_IMODE(os.stat(path).st_mode)


def _same_file(a, b) -> bool:
    return os.path.realpath(a) == os.path.realpath(b)


def _wrap_settings_copy(monkeypatch, settings: Path, act):
    """Wrap ``shutil.copy2`` for every writer; ``act`` runs only for the settings file.

    Every other copy (hook scripts, rule files) goes to the real function.
    """

    def wrapper(src, dst, *args, **kwargs):
        if _same_file(src, settings):
            return act(src, dst)
        return REAL_COPY2(src, dst, *args, **kwargs)

    monkeypatch.setattr(shutil, "copy2", wrapper)


def _write(writer: str, mods, home: Path, settings: Path, retention):
    """Run one settings writer; returns its (ok, message) result."""
    if writer in ("hook", "hook-malformed"):
        return mods.hooks.install_hooks(settings)
    if writer == "defaults":
        return mods.setup.apply_settings_defaults(home)
    retention.write_settings(settings, {"keep": 1, "cleanupPeriodDays": 90})
    return True, ""


# ---------------------------------------------------------------------------
# Settings backup: numbered, private, cleaned up
# ---------------------------------------------------------------------------


def test_two_writes_in_one_second_keep_both_backups(
    mods, home, settings, shipped, frozen
):
    assert mods.hooks.install_hooks(settings)[0]
    assert mods.setup.apply_settings_defaults(home)[0]

    base = f"settings.json.bak.{STAMP}"
    assert _backups(settings) == [base, base + "-2"]
    assert (settings.parent / base).read_bytes() == ORIGINAL


def test_three_writes_in_one_second_number_the_backups(
    mods, home, settings, shipped, frozen
):
    assert mods.hooks.install_hooks(settings)[0]
    assert mods.setup.install_rules(home)[0]
    assert mods.setup.apply_settings_defaults(home)[0]

    base = f"settings.json.bak.{STAMP}"
    assert _backups(settings) == [base, base + "-2", base + "-3"]
    assert (settings.parent / base).read_bytes() == ORIGINAL
    second = json.loads((settings.parent / (base + "-2")).read_text(encoding="utf-8"))
    third = json.loads((settings.parent / (base + "-3")).read_text(encoding="utf-8"))
    # In order: the second was taken after the hook step and before the rules
    # step, the third after the rules step.
    assert "hooks" in second and "claudeMdExcludes" not in second
    assert "claudeMdExcludes" in third


def test_retention_script_does_not_overwrite_a_backup(settings, retention, frozen):
    taken = settings.parent / f"settings.json.bak.{STAMP}"
    taken.write_text("earlier backup", encoding="utf-8")

    retention.write_settings(settings, {"keep": 1, "cleanupPeriodDays": 90})

    assert taken.read_text(encoding="utf-8") == "earlier backup"
    second = settings.parent / f"settings.json.bak.{STAMP}-2"
    assert second.read_bytes() == ORIGINAL
    assert json.loads(settings.read_text(encoding="utf-8"))["cleanupPeriodDays"] == 90


@pytest.mark.parametrize("writer", ["hook", "defaults", "retention", "hook-malformed"])
def test_backup_is_private_during_the_copy(
    writer, mods, home, settings, shipped, retention, monkeypatch
):
    if writer == "hook-malformed":
        settings.write_text("{not valid json...", encoding="utf-8")
    seen = []

    def act(src, dst):
        seen.append((os.path.lexists(dst), os.path.lexists(dst) and _mode(Path(dst))))
        return REAL_COPY2(src, dst)

    _wrap_settings_copy(monkeypatch, settings, act)

    ok, _message = _write(writer, mods, home, settings, retention)

    assert ok is (writer != "hook-malformed")
    # The settings file was copied exactly once, and the backup already existed
    # with mode 600 when that copy started.
    assert seen == [(True, 0o600)]


@pytest.mark.parametrize("writer", ["hook", "defaults", "retention"])
def test_failed_backup_copy_leaves_no_partial_backup(
    writer, mods, home, settings, shipped, retention, monkeypatch
):
    earlier = settings.parent / "settings.json.bak.20200101T000000Z"
    earlier.write_text("earlier backup", encoding="utf-8")

    def act(src, dst):
        with open(dst, "wb") as handle:
            handle.write(b"partial")
        raise OSError("disk full")

    _wrap_settings_copy(monkeypatch, settings, act)

    if writer == "retention":
        with pytest.raises(OSError):
            _write(writer, mods, home, settings, retention)
    else:
        ok, message = _write(writer, mods, home, settings, retention)
        assert ok is False, message
        assert "disk full" in message

    assert _backups(settings) == [earlier.name]
    assert earlier.read_text(encoding="utf-8") == "earlier backup"
    assert settings.read_bytes() == ORIGINAL


@pytest.mark.parametrize("writer", ["hook", "defaults", "retention"])
def test_occupied_backup_name_is_reported(
    writer, mods, home, settings, shipped, retention, frozen, tmp_path
):
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    link_target = elsewhere / "never-created"
    link = settings.parent / f"settings.json.bak.{STAMP}"
    link.symlink_to(link_target)

    if writer == "retention":
        with pytest.raises(OSError):
            _write(writer, mods, home, settings, retention)
    else:
        ok, message = _write(writer, mods, home, settings, retention)
        assert ok is False, message
        assert str(settings) in message

    assert link.is_symlink()
    assert os.readlink(link) == str(link_target)
    assert not os.path.lexists(link_target)
    assert settings.read_bytes() == ORIGINAL


def test_playwright_step_warns_when_the_settings_backup_fails(
    mods, home, settings, tmp_path, monkeypatch
):
    if not sys.platform.startswith("linux"):
        pytest.skip("the browser step only writes settings on Linux")
    before = json.dumps(
        {"env": {"PLAYWRIGHT_MCP_EXECUTABLE_PATH": str(tmp_path / "gone" / "chrome")}}
    ).encode()
    settings.write_bytes(before)
    browser = tmp_path / "chrome"
    browser.write_text("", encoding="utf-8")
    # No browser is installed and the network is never used.
    monkeypatch.setattr(mods.setup, "_newest_chromium", lambda _folder: browser)

    def act(src, dst):
        raise OSError("disk full")

    _wrap_settings_copy(monkeypatch, settings, act)

    ok, message = mods.setup.configure_playwright_browser(home)

    assert ok is True
    assert str(settings) in message
    assert "disk full" in message
    assert settings.read_bytes() == before


def test_rules_step_prints_its_settings_backup(mods, home, settings):
    ok, message = mods.setup.install_rules(home)

    assert ok, message
    backups = _backups(settings)
    assert len(backups) == 1
    assert str(settings.parent / backups[0]) in message


# ---------------------------------------------------------------------------
# Settings permissions, links, and files that cannot be read as text
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("umask", [0o022, 0o077])
@pytest.mark.parametrize("mode", [0o600, 0o640, 0o644])
def test_rewrite_keeps_the_file_mode(mode, umask, mods, settings, shipped):
    os.chmod(settings, mode)
    old = os.umask(umask)
    try:
        ok, message = mods.hooks.install_hooks(settings)
    finally:
        os.umask(old)

    assert ok, message
    assert "hooks" in json.loads(settings.read_text(encoding="utf-8"))
    assert _mode(settings) == mode


def test_new_settings_file_is_private(mods, home, shipped):
    target = home / ".claude" / "settings.json"
    old = os.umask(0o022)
    try:
        ok, message = mods.hooks.install_hooks(target)
    finally:
        os.umask(old)

    assert ok, message
    assert _mode(target) == 0o600


def test_temporary_file_is_never_more_readable(mods, settings, shipped, monkeypatch):
    os.chmod(settings, 0o644)
    real_chmod, real_replace = os.chmod, os.replace
    at_chmod, at_swap = [], []

    def is_temporary(path) -> bool:
        return os.path.basename(os.fspath(path)).startswith(".settings.json.tmp.")

    def chmod(path, mode, *args, **kwargs):
        if is_temporary(path):
            # Still private, and the content is already complete.
            content = json.loads(Path(path).read_text(encoding="utf-8"))
            at_chmod.append((_mode(Path(path)), "hooks" in content))
        return real_chmod(path, mode, *args, **kwargs)

    def replace(src, dst, *args, **kwargs):
        if is_temporary(src):
            at_swap.append(_mode(Path(src)))
        return real_replace(src, dst, *args, **kwargs)

    monkeypatch.setattr(mods.hooks.os, "chmod", chmod)
    monkeypatch.setattr(mods.hooks.os, "replace", replace)

    ok, message = mods.hooks.install_hooks(settings)

    assert ok, message
    assert at_chmod == [(0o600, True)], "no chmod of the temporary file was seen"
    assert at_swap == [0o644]
    assert _mode(settings) == 0o644


def test_linked_settings_file_stays_a_link(mods, home, shipped, tmp_path):
    real = tmp_path / "dotfiles" / "claude-settings.json"
    real.parent.mkdir()
    real.write_bytes(ORIGINAL)
    link = home / ".claude" / "settings.json"
    link.symlink_to(real)

    ok, message = mods.hooks.install_hooks(link)

    assert ok, message
    assert link.is_symlink()
    assert os.readlink(link) == str(real)
    written = json.loads(real.read_text(encoding="utf-8"))
    assert written["keep"] == 1 and "hooks" in written


def test_settings_link_with_a_missing_target_folder(mods, home, shipped, tmp_path):
    real = tmp_path / "not-made-yet" / "claude-settings.json"
    link = home / ".claude" / "settings.json"
    link.symlink_to(real)

    ok, message = mods.hooks.install_hooks(link)

    assert ok, message
    assert link.is_symlink()
    assert os.readlink(link) == str(real)
    assert real.parent.is_dir()
    assert "hooks" in json.loads(real.read_text(encoding="utf-8"))
    assert _mode(real) == 0o600


def test_hook_merge_reports_a_file_that_is_not_utf8(mods, settings, shipped):
    not_utf8 = b'\xff\xfe{"keep": 1}'
    settings.write_bytes(not_utf8)

    ok, message = mods.hooks.install_hooks(settings)

    assert ok is False
    assert "refusing to write" in message
    backups = _backups(settings)
    assert len(backups) == 1
    assert str(settings.parent / backups[0]) in message
    assert settings.read_bytes() == not_utf8


def test_user_setup_reports_a_file_that_is_not_utf8(mods, home, settings):
    not_utf8 = b'\xff\xfe{"keep": 1}'
    settings.write_bytes(not_utf8)

    for step in (mods.setup.apply_settings_defaults, mods.setup.install_rules):
        ok, message = step(home)
        assert ok is False, step.__name__
        assert "left untouched" in message
        assert settings.read_bytes() == not_utf8


# ---------------------------------------------------------------------------
# Hook-script copy: a script that is a link
# ---------------------------------------------------------------------------


def _linked_script(
    home: Path, tmp_path: Path, content: str | None
) -> tuple[Path, Path]:
    """Put a link at hooks/freshness-pre-edit.sh; returns (link, the file behind it).

    ``content`` None leaves the file behind the link missing (a dangling link);
    its folder exists, so a write through the link would create it.
    """
    behind = tmp_path / "my-scripts" / "pre-edit.sh"
    behind.parent.mkdir()
    if content is not None:
        behind.write_text(content, encoding="utf-8")
        os.chmod(behind, 0o644)
    hooks_dir = home / ".claude" / "hooks"
    hooks_dir.mkdir()
    link = hooks_dir / "freshness-pre-edit.sh"
    link.symlink_to(behind)
    return link, behind


def test_linked_hook_script_is_saved_then_updated(mods, home, shipped, tmp_path):
    link, behind = _linked_script(home, tmp_path, "my own version\n")

    ok, message = mods.hooks.install_hooks(
        home / ".claude" / "settings.json", force=True
    )

    assert ok, message
    assert link.is_symlink()
    assert os.readlink(link) == str(behind)
    assert behind.read_text(encoding="utf-8") == SHIPPED
    saved = list(link.parent.glob("freshness-pre-edit.sh.bak.*"))
    assert len(saved) == 1
    assert saved[0].read_text(encoding="utf-8") == "my own version\n"
    assert str(saved[0]) in message


@pytest.mark.parametrize("force", [True, False])
def test_dangling_hook_script_link_is_reported_as_failed(
    force, mods, home, shipped, tmp_path
):
    link, behind = _linked_script(home, tmp_path, None)

    ok, message = mods.hooks.install_hooks(
        home / ".claude" / "settings.json", force=force
    )

    assert ok is False
    assert "Failed to copy" in message
    failed = [line for line in message.splitlines() if "freshness-pre-edit.sh:" in line]
    assert failed and "dangling" in failed[0]
    assert link.is_symlink()
    assert not os.path.lexists(behind)
    other = link.parent / "freshness-post-read.sh"
    assert other.read_text(encoding="utf-8") == SHIPPED


def test_linked_hook_script_whose_save_fails_is_not_written(
    mods, home, shipped, tmp_path, monkeypatch
):
    link, behind = _linked_script(home, tmp_path, "my own version\n")
    raised = []

    def copy2(src, dst, *args, **kwargs):
        if os.fspath(src) == str(link):
            raised.append((os.fspath(src), os.fspath(dst)))
            raise OSError("disk full")
        return REAL_COPY2(src, dst, *args, **kwargs)

    monkeypatch.setattr(mods.keep.shutil, "copy2", copy2)

    ok, message = mods.hooks.install_hooks(
        home / ".claude" / "settings.json", force=True
    )

    assert len(raised) == 1
    assert behind.read_text(encoding="utf-8") == "my own version\n"
    assert _mode(behind) == 0o644
    assert link.is_symlink()
    assert os.readlink(link) == str(behind)
    assert ok is False
    assert "freshness-pre-edit.sh: disk full" in message
    other = link.parent / "freshness-post-read.sh"
    assert other.read_text(encoding="utf-8") == SHIPPED
