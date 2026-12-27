"""Safety of the skill installer (sub-issue 1799 of issue 1766).

A skill name must never make the installer delete anything but that skill's own folder,
a failed reinstall must leave the old skill in place, and a run that installed nothing
must not report success. Every test works in a throwaway home under ``tmp_path`` and sets
``HOME`` and ``CLAUDE_CONFIG_DIR`` before the code under test is imported; nothing here
touches the real ``~/.claude`` or the network.
"""

from __future__ import annotations

import importlib
import os
from pathlib import Path

import pytest
from click.testing import CliRunner

REFUSAL = "is a link or a file, not a folder"
SKILL = "confidence-check"


@pytest.fixture
def home(tmp_path, monkeypatch):
    """A throwaway home with files of the user's own in it, set before any import."""
    home = tmp_path / "home"
    (home / ".claude" / "skills").mkdir(parents=True)
    (home / ".claude" / "hooks").mkdir()
    (home / ".claude" / "settings.json").write_text('{"keep": 1}')
    (home / ".claude" / "hooks" / "mine.sh").write_text("mine")
    scratch = home / "scratch-skill"
    scratch.mkdir()
    (scratch / "SKILL.md").write_text("scratch")
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(home / ".claude"))
    return home


@pytest.fixture
def skill_mod(home):
    return importlib.import_module("superclaude.cli.install_skill")


@pytest.fixture
def skills_mod(home):
    return importlib.import_module("superclaude.cli.install_skills")


def _snapshot(root: Path) -> dict:
    """Every entry under ``root``: a link's target, a folder marker or a file's bytes."""
    seen = {}
    for folder, dirnames, filenames in os.walk(root, followlinks=False):
        for name in dirnames + filenames:
            path = Path(folder) / name
            rel = str(path.relative_to(root))
            if path.is_symlink():
                seen[rel] = ("link", os.readlink(path))
            elif path.is_dir():
                seen[rel] = ("dir",)
            else:
                seen[rel] = path.read_bytes()
    return seen


def _old_skill(home: Path, name: str = SKILL) -> Path:
    """An installed copy of ``name`` whose bytes differ from the shipped ones."""
    folder = home / ".claude" / "skills" / name
    folder.mkdir()
    (folder / "SKILL.md").write_text("old copy")
    return folder


def _patch_rename(monkeypatch, behaviour):
    """Route the installer's renames through ``behaviour(step, real, src, dst)``.

    ``step`` is ``first`` (installed copy into the temporary folder), ``second`` (new copy
    into place) or ``put-back``; any other rename runs unchanged.
    """
    real = os.rename

    def fake(src, dst, *args, **kwargs):
        src_name, dst_name = Path(src).name, Path(dst).name
        if src_name == "new":
            step = "second"
        elif src_name == "old":
            step = "put-back"
        elif dst_name == "old":
            step = "first"
        else:
            return real(src, dst, *args, **kwargs)
        return behaviour(step, real, src, dst)

    monkeypatch.setattr(os, "rename", fake)


@pytest.mark.parametrize(
    "name",
    ["..", ".", "", "../hooks", "<scratch path>", "sc-recommend/", "../x"],
)
def test_force_with_an_unsafe_name_changes_nothing(home, skill_mod, name):
    # "../x" is a guard case: it is refused on the unfixed code too.
    if name == "<scratch path>":
        name = str(home / "scratch-skill")
    target = home / ".claude" / "skills"
    before = _snapshot(home)

    result = skill_mod.install_skill_command(name, target, force=True)

    assert result == (False, f"Skill '{name}' not found")
    assert _snapshot(home) == before


def test_install_skill_command_line_refuses_dot_dot(home):
    main = importlib.import_module("superclaude.cli.main").main
    target = home / ".claude" / "skills"
    before = _snapshot(home)

    result = CliRunner().invoke(
        main, ["install-skill", "..", "--force", "--target", str(target)]
    )

    assert result.exit_code == 1, result.output
    assert _snapshot(home) == before


def test_failed_copy_keeps_the_installed_skill(home, skill_mod, monkeypatch):
    target = home / ".claude" / "skills"
    _old_skill(home)
    before = _snapshot(home)

    def copy_then_fail(src, dst, *args, **kwargs):
        Path(dst).mkdir(parents=True)
        (Path(dst) / "half.txt").write_text("half a copy")
        raise OSError("disk full")

    monkeypatch.setattr(skill_mod.shutil, "copytree", copy_then_fail)

    ok, message = skill_mod.install_skill_command(SKILL, target, force=True)

    assert not ok, message
    assert (target / SKILL / "SKILL.md").read_text() == "old copy"
    assert [p.name for p in target.iterdir() if p.name.startswith(".install-")] == []
    assert _snapshot(home) == before


def test_failed_swap_puts_the_old_skill_back(home, skill_mod, monkeypatch):
    target = home / ".claude" / "skills"
    _old_skill(home)
    before = _snapshot(home)

    def behaviour(step, real, src, dst):
        if step == "second":
            raise OSError("rename refused")
        return real(src, dst)

    _patch_rename(monkeypatch, behaviour)

    ok, message = skill_mod.install_skill_command(SKILL, target, force=True)

    assert not ok, message
    assert (target / SKILL / "SKILL.md").read_text() == "old copy"
    assert _snapshot(home) == before


def test_failed_put_back_keeps_and_names_the_old_copy(home, skill_mod, monkeypatch):
    target = home / ".claude" / "skills"
    _old_skill(home)

    def behaviour(step, real, src, dst):
        if step in ("second", "put-back"):
            raise OSError("rename refused")
        return real(src, dst)

    _patch_rename(monkeypatch, behaviour)

    ok, message = skill_mod.install_skill_command(SKILL, target, force=True)

    assert not ok, message
    assert "The previous copy is at " in message
    kept = Path(message.rsplit("The previous copy is at ", 1)[1])
    assert kept.parent.parent == target and kept.name == "old"
    assert (kept / "SKILL.md").read_text() == "old copy"


def test_success_names_an_old_copy_that_could_not_be_removed(home, skill_mod):
    target = home / ".claude" / "skills"
    locked = _old_skill(home) / "mine"
    locked.mkdir()
    (locked / "note.txt").write_text("my note")
    locked.chmod(0o555)
    try:
        ok, message = skill_mod.install_skill_command(SKILL, target, force=True)
        if os.geteuid() == 0:
            pytest.skip("root removes a read-only folder")
        assert ok, message
        kept = Path(message.rsplit("The previous copy is at ", 1)[1])
        assert (kept / "mine" / "note.txt").read_text() == "my note"
    finally:
        for left in target.rglob("mine"):
            left.chmod(0o755)


@pytest.mark.parametrize(
    "case",
    [
        "first",
        "second",
        "second-and-put-back",
        "second-and-interrupted-put-back",
        "failed-second-and-interrupted-put-back",
    ],
)
def test_interrupted_swap_keeps_the_old_skill(
    home, skill_mod, monkeypatch, capsys, case
):
    target = home / ".claude" / "skills"
    _old_skill(home)
    before = _snapshot(home)

    def behaviour(step, real, src, dst):
        if step == "first":
            real(src, dst)  # the old copy really moves, then Ctrl-C arrives
            if case == "first":
                raise KeyboardInterrupt
            return None
        if step == "second":
            if case == "failed-second-and-interrupted-put-back":
                raise OSError("rename refused")
            raise KeyboardInterrupt
        if case == "second-and-put-back":
            raise OSError("rename refused")
        if case.endswith("interrupted-put-back"):
            raise KeyboardInterrupt  # a second Ctrl-C while the old copy goes back
        return real(src, dst)

    _patch_rename(monkeypatch, behaviour)

    with pytest.raises(KeyboardInterrupt):
        skill_mod.install_skill_command(SKILL, target, force=True)

    if case not in ("first", "second"):
        kept = [p / "old" for p in target.iterdir() if p.name.startswith(".install-")]
        assert len(kept) == 1
        assert (kept[0] / "SKILL.md").read_text() == "old copy"
        assert str(kept[0]) in capsys.readouterr().err
    else:
        assert (target / SKILL / "SKILL.md").read_text() == "old copy"
        assert _snapshot(home) == before


def test_linked_skill_is_refused_and_its_target_untouched(home, skill_mod):
    target = home / ".claude" / "skills"
    real_folder = home / "my-own-skill"
    real_folder.mkdir()
    (real_folder / "SKILL.md").write_text("mine")
    (target / SKILL).symlink_to(real_folder)
    before = _snapshot(home)

    ok, message = skill_mod.install_skill_command(SKILL, target, force=True)

    assert not ok, message
    assert REFUSAL in message
    assert _snapshot(home) == before


@pytest.mark.parametrize("force", [True, False])
@pytest.mark.parametrize("how", ["one skill", "all skills"])
def test_dangling_skill_link_is_refused(
    home, skill_mod, skills_mod, monkeypatch, force, how
):
    target = home / ".claude" / "skills"
    missing = home / "gone"
    link = target / SKILL
    link.symlink_to(missing)

    if how == "one skill":
        ok, message = skill_mod.install_skill_command(SKILL, target, force=force)
    else:
        monkeypatch.setattr(skills_mod, "list_available_skills", lambda: [SKILL])
        ok, message = skills_mod.install_all_skills(target_path=target, force=force)

    assert not ok, message
    assert REFUSAL in message
    assert link.is_symlink() and os.readlink(link) == str(missing)
    assert not missing.exists()


def test_plain_file_at_the_skill_place_is_refused(home, skill_mod):
    target = home / ".claude" / "skills"
    (target / SKILL).write_text("a file of mine")
    before = _snapshot(home)

    ok, message = skill_mod.install_skill_command(SKILL, target, force=True)

    assert not ok, message
    assert (target / SKILL).read_text() == "a file of mine"
    assert _snapshot(home) == before


def test_forced_run_continues_past_a_linked_skill(
    home, skill_mod, skills_mod, monkeypatch
):
    target = home / ".claude" / "skills"
    shipped = [
        name
        for name in skill_mod.list_available_skills()
        if not skills_mod._has_corresponding_command(name)
    ]
    linked, other = shipped[0], shipped[1]
    real_folder = home / "my-own-skill"
    real_folder.mkdir()
    (real_folder / "SKILL.md").write_text("mine")
    (target / linked).symlink_to(real_folder)
    monkeypatch.setattr(skills_mod, "list_available_skills", lambda: [linked, other])

    ok, message = skills_mod.install_all_skills(target_path=target, force=True)

    assert ok is False
    assert f"- {linked}: " in message
    assert (target / linked).is_symlink()
    assert (real_folder / "SKILL.md").read_text() == "mine"
    assert (target / other).is_dir() and not (target / other).is_symlink()


@pytest.mark.parametrize("names", [["a-one", "b-two", "c-three"], ["a-one"]])
def test_every_skill_failing_is_a_failure(home, skills_mod, monkeypatch, names):
    monkeypatch.setattr(skills_mod, "list_available_skills", lambda: list(names))
    monkeypatch.setattr(
        skills_mod, "install_skill_command", lambda **kwargs: (False, "boom")
    )

    ok, message = skills_mod.install_all_skills(
        target_path=home / ".claude" / "skills", force=True
    )

    assert ok is False
    for name in names:
        assert name in message


def test_empty_shipped_list_is_a_failure(home, skills_mod, monkeypatch):
    monkeypatch.setattr(skills_mod, "list_available_skills", lambda: [])

    ok, message = skills_mod.install_all_skills(
        target_path=home / ".claude" / "skills", force=True
    )

    assert ok is False
    assert "no skills found in the package" in message


def test_skill_served_by_a_command_is_kept_and_named(home, skills_mod, monkeypatch):
    target = home / ".claude" / "skills"
    older = _old_skill(home, "sc-demo")
    monkeypatch.setattr(skills_mod, "list_available_skills", lambda: ["sc-demo"])
    monkeypatch.setattr(
        skills_mod, "_has_corresponding_command", lambda name: name == "sc-demo"
    )

    ok, message = skills_mod.install_all_skills(target_path=target, force=True)

    assert ok, message
    assert (older / "SKILL.md").read_text() == "old copy"
    assert "rm -r" in message
    assert str(older) in message


def test_root_skills_folder_of_a_checkout_is_not_read(
    home, skill_mod, monkeypatch, tmp_path
):
    checkout = tmp_path / "checkout"
    for base, name in (("src/superclaude/skills", "packaged"), ("skills", "rootonly")):
        (checkout / base / name).mkdir(parents=True)
        (checkout / base / name / "SKILL.md").write_text(name)
    monkeypatch.setattr(
        skill_mod,
        "__file__",
        str(checkout / "src" / "superclaude" / "cli" / "install_skill.py"),
    )

    assert skill_mod.list_available_skills() == ["packaged"]
    assert skill_mod._get_skill_source("rootonly") is None
