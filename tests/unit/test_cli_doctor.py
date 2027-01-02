"""Tests for global command-to-skill installation health checks."""

import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from superclaude.cli.doctor import (
    _check_ccsession,
    _check_codegraph,
    _check_skills_installed,
)
from superclaude.cli.install_commands import install_commands
from superclaude.cli.install_skills import install_all_skills


def _write_command(commands_dir: Path, name: str, skill_name: str) -> None:
    commands_dir.mkdir(parents=True, exist_ok=True)
    (commands_dir / f"{name}.md").write_text(
        f"# /sc:{name}\n\n## Activation\n\n> Skill {skill_name}\n",
        encoding="utf-8",
    )


def _write_skill(skills_dir: Path, directory_name: str) -> None:
    skill_dir = skills_dir / directory_name
    skill_dir.mkdir(parents=True, exist_ok=True)
    (skill_dir / "SKILL.md").write_text(
        f"---\nname: {directory_name}\n---\n",
        encoding="utf-8",
    )


def test_skill_check_fails_for_unresolved_command_dependency(tmp_path):
    skills_dir = tmp_path / "skills"
    commands_dir = tmp_path / "commands" / "sc"
    _write_command(commands_dir, "recommend", "sc-recommend")

    result = _check_skills_installed(skills_dir=skills_dir, commands_dir=commands_dir)

    assert result["passed"] is False
    assert result["details"] == ["Missing command-required skill(s): sc-recommend"]


def test_skill_check_resolves_direct_and_namespaced_dependencies(tmp_path):
    skills_dir = tmp_path / "skills"
    commands_dir = tmp_path / "commands" / "sc"
    _write_command(commands_dir, "recommend", "sc-recommend")
    _write_command(commands_dir, "reflect", "sc:reflect-protocol")
    _write_skill(skills_dir, "sc-recommend")
    _write_skill(skills_dir, "sc-reflect-protocol")

    result = _check_skills_installed(skills_dir=skills_dir, commands_dir=commands_dir)

    assert result["passed"] is True
    assert result["details"][0].startswith("2 skill(s) installed:")


def test_skill_check_remains_optional_without_installed_commands(tmp_path):
    result = _check_skills_installed(
        skills_dir=tmp_path / "skills",
        commands_dir=tmp_path / "commands" / "sc",
    )

    assert result == {
        "name": "Skills installed",
        "passed": True,
        "details": ["No skills installed (optional)"],
    }


def test_isolated_install_resolves_every_command_dependency(tmp_path):
    commands_dir = tmp_path / "commands" / "sc"
    skills_dir = tmp_path / "skills"

    commands_ok, _ = install_commands(target_path=commands_dir, force=True)
    skills_ok, _ = install_all_skills(target_path=skills_dir, force=True)
    result = _check_skills_installed(skills_dir=skills_dir, commands_dir=commands_dir)

    assert commands_ok is True
    assert skills_ok is True
    assert (skills_dir / "sc-recommend" / "SKILL.md").exists()
    assert result["passed"] is True, result["details"]


NAME_HOOK = "~/.claude/skills/ccsession-tag/hooks/session-name.sh"


@pytest.fixture
def ccsession_home(tmp_path, monkeypatch):
    skill = tmp_path / ".claude/skills/ccsession-tag"
    (skill / "hooks").mkdir(parents=True)
    (skill / "SKILL.md").write_text("skill")
    (skill / "ccsession").write_text("wrapper")
    (skill / "ccsession-orca").write_text("orca wrapper")
    (skill / "hooks/session-start.sh").write_text("hook")
    (skill / "hooks/session-name.sh").write_text("hook")
    (tmp_path / ".claude/ccsession.env").write_text("secret-value")
    settings = tmp_path / ".claude/settings.json"
    name_hook = [{"hooks": [{"command": NAME_HOOK}]}]
    settings.write_text(
        json.dumps(
            {
                "hooks": {
                    "SessionStart": [
                        {
                            "matcher": "startup|resume",
                            "hooks": [
                                {
                                    "command": "~/.claude/skills/ccsession-tag/hooks/session-start.sh"
                                }
                            ],
                        }
                    ],
                    "UserPromptSubmit": name_hook,
                    "SessionEnd": name_hook,
                }
            }
        )
    )
    bin_path = tmp_path / ".local/bin/ccsession"
    bin_path.parent.mkdir(parents=True)
    bin_path.symlink_to(skill / "ccsession")
    (bin_path.parent / "ccsession-orca").symlink_to(skill / "ccsession-orca")
    monkeypatch.setenv("PATH", str(bin_path.parent))
    return tmp_path


@pytest.mark.parametrize(
    "missing",
    [
        ".claude/skills/ccsession-tag/ccsession",
        ".claude/skills/ccsession-tag/ccsession-orca",
        ".claude/skills/ccsession-tag/hooks/session-start.sh",
        ".claude/skills/ccsession-tag/hooks/session-name.sh",
        ".claude/ccsession.env",
        ".local/bin/ccsession",
        ".local/bin/ccsession-orca",
        ".claude/settings.json",
    ],
)
def test_ccsession_doctor_reports_missing(ccsession_home, missing):
    (ccsession_home / missing).unlink()
    result = _check_ccsession(home=ccsession_home)
    assert result["passed"] is False
    assert "secret-value" not in str(result)


def test_ccsession_doctor_rejects_env_directory(ccsession_home):
    env = ccsession_home / ".claude/ccsession.env"
    env.unlink()
    env.mkdir()
    result = _check_ccsession(home=ccsession_home)
    assert result["passed"] is False
    assert str(env) in result["details"]


def test_ccsession_doctor_reports_missing_skill(ccsession_home):
    (ccsession_home / ".claude/skills/ccsession-tag").rename(
        ccsession_home / "removed-skill"
    )
    result = _check_ccsession(home=ccsession_home)
    assert result["passed"] is False
    assert "ccsession-tag" in str(result["details"])


@pytest.mark.parametrize("name", ["ccsession", "ccsession-orca"])
@pytest.mark.parametrize("kind", ["file", "foreign_symlink"])
def test_ccsession_doctor_reports_collision(ccsession_home, kind, name):
    binary = ccsession_home / ".local/bin" / name
    binary.unlink()
    if kind == "file":
        binary.write_text("user file")
    else:
        binary.symlink_to(ccsession_home / "foreign")
    result = _check_ccsession(home=ccsession_home)
    assert result["passed"] is False
    assert "collision" in str(result["details"])


def test_ccsession_doctor_accepts_placeholder_env_and_warns_about_path(
    ccsession_home, monkeypatch
):
    (ccsession_home / ".claude/ccsession.env").write_text("# placeholder")
    monkeypatch.setenv("PATH", "/usr/bin")
    result = _check_ccsession(home=ccsession_home)
    assert result["passed"] is True
    assert "warning" in result["name"]
    assert "placeholder" not in str(result)


def test_ccsession_doctor_accepts_install_sh_legacy_hook(ccsession_home):
    settings = ccsession_home / ".claude/settings.json"
    hooks = f"{ccsession_home}/.claude/skills/ccsession-tag/hooks"
    start = [{"hooks": [{"command": f'bash "{hooks}/session-start.sh"'}]}]
    name = [{"hooks": [{"command": f'bash "{hooks}/session-name.sh"'}]}]
    settings.write_text(
        json.dumps(
            {
                "hooks": {
                    "SessionStart": start,
                    "UserPromptSubmit": name,
                    "SessionEnd": name,
                }
            }
        )
    )
    assert _check_ccsession(home=ccsession_home)["passed"] is True
    settings.write_text("malformed")
    assert _check_ccsession(home=ccsession_home)["passed"] is False


@pytest.mark.parametrize("event", ["UserPromptSubmit", "SessionEnd"])
def test_ccsession_doctor_reports_a_missing_rename_hook(ccsession_home, event):
    # Without it a name given with /rename never reaches ccsession's list.
    settings = ccsession_home / ".claude/settings.json"
    data = json.loads(settings.read_text())
    del data["hooks"][event]
    settings.write_text(json.dumps(data))
    result = _check_ccsession(home=ccsession_home)
    assert result["passed"] is False
    assert f"ccsession {event} hook not registered" in str(result["details"])


# --- codegraph MCP registration (spec 2.7) -------------------------------------------------


@pytest.fixture
def cg_home(tmp_path, monkeypatch):
    home = tmp_path / "home"
    (home / ".claude").mkdir(parents=True)
    path_dir = tmp_path / "pathbin"
    path_dir.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(home))
    monkeypatch.setenv("PATH", str(path_dir))
    return SimpleNamespace(home=home, path=path_dir, tmp=tmp_path)


def _stub(path: Path, version: str = "1.6.2") -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"#!/bin/sh\necho {version}\n")
    path.chmod(0o755)
    return path


def _register(cg_home, command, **extra):
    entry = {"type": "stdio", "command": str(command), "args": ["serve", "--mcp"]}
    (cg_home.home / ".claude.json").write_text(
        json.dumps({"mcpServers": {"codegraph": {**entry, **extra}}})
    )


def _details(result):
    return "\n".join(result["details"])


def test_codegraph_doctor_fails_only_for_a_dangling_registered_command(cg_home):
    _register(cg_home, cg_home.tmp / "gone" / "codegraph")
    result = _check_codegraph(home=cg_home.home)
    assert result["passed"] is False
    assert "not an executable file" in _details(result)
    assert "Ready for Serena retirement: no" in _details(result)


def test_codegraph_doctor_resolves_a_bare_command_name_through_path(cg_home):
    _stub(cg_home.path / "codegraph")
    _register(cg_home, "codegraph")
    result = _check_codegraph(home=cg_home.home)
    assert result["passed"] is True
    assert "not an executable" not in _details(result)
    assert "pin is" not in _details(result)


def test_codegraph_doctor_passes_with_a_detail_when_the_entry_is_missing(cg_home):
    result = _check_codegraph(home=cg_home.home)
    assert result["passed"] is True
    assert "no codegraph registration" in _details(result)


def test_codegraph_doctor_reports_version_drift_but_passes(cg_home):
    old = _stub(cg_home.tmp / "old" / "codegraph", "1.5.0")
    _register(cg_home, old)
    result = _check_codegraph(home=cg_home.home)
    assert result["passed"] is True
    assert "prints 1.5.0, the pin is 1.6.2" in _details(result)


def test_codegraph_doctor_reports_upstream_leftovers_but_passes(cg_home):
    good = _stub(cg_home.tmp / "good" / "codegraph")
    _register(cg_home, good)
    (cg_home.home / ".claude/settings.json").write_text(
        json.dumps(
            {
                "hooks": {
                    "UserPromptSubmit": [
                        {"hooks": [{"command": "codegraph prompt-hook"}]}
                    ]
                }
            }
        )
    )
    (cg_home.home / ".claude/CLAUDE.md").write_text(
        "x\n<!-- CODEGRAPH_START -->\nstuff\n<!-- CODEGRAPH_END -->\n"
    )
    result = _check_codegraph(home=cg_home.home)
    assert result["passed"] is True
    assert "codegraph prompt-hook" in _details(result)
    assert "CODEGRAPH_START" in _details(result)


def test_codegraph_doctor_passes_when_claude_json_is_unreadable(cg_home):
    (cg_home.home / ".claude.json").write_text("{broken")
    result = _check_codegraph(home=cg_home.home)
    assert result["passed"] is True
    assert "unknown" in _details(result)


def test_codegraph_doctor_always_reports_serena_retirement_readiness(cg_home):
    good = _stub(cg_home.tmp / "good" / "codegraph")
    _register(cg_home, good)
    details = _details(_check_codegraph(home=cg_home.home))
    assert "Ready for Serena retirement: yes" in details


def test_run_doctor_includes_the_codegraph_check(cg_home):
    from superclaude.cli.doctor import run_doctor

    assert any(
        c["name"] == "codegraph MCP registration" for c in run_doctor()["checks"]
    )


_MISSING_LINE = "no codegraph registration; run `superclaude install`"


def _doctor_output(*args):
    from click.testing import CliRunner

    from superclaude.cli.main import main

    return CliRunner().invoke(main, ["doctor", *args]).output


def test_doctor_prints_the_missing_codegraph_registration_without_verbose(cg_home):
    output = _doctor_output()
    lines = output.splitlines()
    heading = lines.index("✅ codegraph MCP registration")
    assert lines[heading + 1].strip() == _MISSING_LINE
    # The other detail lines stay behind --verbose.
    assert "Ready for Serena retirement" not in output


def test_doctor_prints_the_missing_registration_once_with_verbose(cg_home):
    output = _doctor_output("--verbose")
    assert output.count(_MISSING_LINE) == 1
    assert "Ready for Serena retirement" in output


def test_doctor_prints_no_missing_line_when_codegraph_is_registered(cg_home):
    _register(cg_home, _stub(cg_home.tmp / "good" / "codegraph"))
    assert _MISSING_LINE not in _doctor_output()


@pytest.mark.parametrize("kind", ["not-utf8", "broken-link"])
def test_skill_check_names_an_unreadable_command_file(tmp_path, kind):
    skills_dir = tmp_path / "skills"
    commands_dir = tmp_path / "commands" / "sc"
    commands_dir.mkdir(parents=True)
    unreadable = [commands_dir / "bad.md", commands_dir / "worse.md"]
    for path in unreadable:
        if kind == "not-utf8":
            path.write_bytes(b"\xff\xfe\x00")
        else:
            path.symlink_to(tmp_path / "no-such-folder" / path.name)
    line = "Could not read command file(s): " + ", ".join(
        sorted(str(path) for path in unreadable)
    )

    def check():
        result = _check_skills_installed(
            skills_dir=skills_dir, commands_dir=commands_dir
        )
        assert result["passed"] is False
        assert line in result["details"]
        assert result["warnings"] == [line]
        return result

    check()  # only the two unreadable files, no skill
    _write_skill(skills_dir, "sc-other")
    check()  # a skill is installed
    _write_command(commands_dir, "recommend", "sc-recommend")
    # The other files are still checked.
    assert "Missing command-required skill(s): sc-recommend" in check()["details"]


def test_codegraph_check_survives_a_claude_md_that_is_not_utf8(cg_home):
    (cg_home.home / ".claude/CLAUDE.md").write_bytes(b"\xff\xfe\x00")

    result = _check_codegraph(home=cg_home.home)

    assert result["name"] == "codegraph MCP registration"


def test_skill_that_replaced_a_command_is_required_once_commands_are_installed(
    tmp_path,
):
    from superclaude.cli.install_skills import direct_skills

    folders = direct_skills().values()
    assert "sc-impact-protocol" in folders
    skills, commands = tmp_path / "skills", tmp_path / "commands"
    commands.mkdir()
    (commands / "help.md").write_text("# help\n")

    missing = _check_skills_installed(skills, commands, direct_folders=folders)
    assert not missing["passed"]
    assert "sc-impact-protocol" in missing["details"][0]

    (skills / "sc-impact-protocol").mkdir(parents=True)
    (skills / "sc-impact-protocol" / "SKILL.md").write_text("x")
    assert _check_skills_installed(skills, commands, direct_folders=folders)["passed"]
