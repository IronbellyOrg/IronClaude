"""
SuperClaude Doctor Command

Health check for SuperClaude installation.
"""

import json
import os
import shutil
from pathlib import Path
from typing import Any, Dict, Iterable, Optional

from .install_hooks import ccsession_script, is_ccsession_hook
from .install_skills import direct_skills, skill_activation_targets


def run_doctor(verbose: bool = False) -> Dict[str, Any]:
    """
    Run SuperClaude health checks

    Args:
        verbose: Include detailed diagnostic information

    Returns:
        Dict with check results
    """
    checks = []

    # Check 1: pytest plugin loaded
    plugin_check = _check_pytest_plugin()
    checks.append(plugin_check)

    # Check 2: Agents installed
    agents_check = _check_agents_installed()
    checks.append(agents_check)

    # Check 3: Skills installed
    skills_check = _check_skills_installed(direct_folders=direct_skills().values())
    checks.append(skills_check)

    # Check 4: Configuration
    config_check = _check_configuration()
    checks.append(config_check)

    checks.append(_check_ccsession())

    checks.append(_check_codegraph())

    checks.append(_check_retired_mcp())

    return {
        "checks": checks,
        "passed": all(check["passed"] for check in checks),
    }


def _check_ccsession(home: Path | None = None) -> Dict[str, Any]:
    home = Path.home() if home is None else Path(home)
    skill = home / ".claude/skills/ccsession-tag"
    wrapper = skill / "ccsession"
    # Orca's Claude command (Settings > Agents > Claude > Command).
    orca_wrapper = skill / "ccsession-orca"
    bin_path = home / ".local/bin/ccsession"
    settings = home / ".claude/settings.json"
    missing = [
        str(path)
        for path in (
            skill,
            wrapper,
            orca_wrapper,
            skill / "hooks/session-start.sh",
            skill / "hooks/session-name.sh",
            home / ".claude/ccsession.env",
        )
        if not (path.is_dir() if path == skill else path.is_file())
    ]
    for script in (wrapper, orca_wrapper):
        link = bin_path.parent / script.name
        if not link.is_symlink() or link.resolve() != script.resolve():
            missing.append(
                f"{link}: collision"
                if link.exists() or link.is_symlink()
                else str(link)
            )

    try:
        data = json.loads(settings.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        data = {}
    hooks = data.get("hooks", {}) if isinstance(data, dict) else {}
    registrations = hooks.get("SessionStart", []) if isinstance(hooks, dict) else []
    registered = isinstance(registrations, list) and any(
        isinstance(reg, dict)
        and isinstance(reg.get("hooks"), list)
        and any(
            isinstance(hook, dict) and is_ccsession_hook(hook.get("command"))
            for hook in reg["hooks"]
        )
        for reg in registrations
    )
    if not registered:
        missing.append(f"{settings}: ccsession SessionStart hook not registered")
    # Without these a name given with /rename never reaches ccsession's list.
    for event in ("UserPromptSubmit", "SessionEnd"):
        regs = hooks.get(event, []) if isinstance(hooks, dict) else []
        if not (
            isinstance(regs, list)
            and any(
                isinstance(reg, dict)
                and isinstance(reg.get("hooks"), list)
                and any(
                    isinstance(hook, dict)
                    and ccsession_script(hook.get("command")) == "session-name.sh"
                    for hook in reg["hooks"]
                )
                for reg in regs
            )
        ):
            missing.append(f"{settings}: ccsession {event} hook not registered")

    on_path = any(
        Path(entry).expanduser().resolve() == bin_path.parent.resolve()
        for entry in os.environ.get("PATH", "").split(os.pathsep)
        if entry
    )
    return {
        "name": "ccsession installed"
        + (" (warning: ~/.local/bin not on PATH)" if not on_path else ""),
        "passed": not missing,
        "details": missing or ["ccsession skill, launcher, env and hook present"],
    }


def _hook_commands(settings: Any) -> list:
    """Every hook ``command`` string in a parsed settings.json."""
    hooks = settings.get("hooks", {}) if isinstance(settings, dict) else {}
    found = []
    for groups in hooks.values() if isinstance(hooks, dict) else []:
        for group in groups if isinstance(groups, list) else []:
            for hook in group.get("hooks", []) if isinstance(group, dict) else []:
                if isinstance(hook, dict) and isinstance(hook.get("command"), str):
                    found.append(hook["command"])
    return found


def _check_codegraph(home: Path | None = None) -> Dict[str, Any]:
    """codegraph MCP registration.

    Fails only when the registered command is not an executable: codegraph tools
    would be missing from every session. Everything else is a detail line.
    A missing registration still passes; its line is also returned under
    ``warnings`` so ``superclaude doctor`` prints it without ``--verbose``.
    ``./update.sh`` runs doctor only after ``install`` exited 0, so presence is
    already enforced there.
    """
    from . import install_codegraph, install_mcp

    home = Path.home() if home is None else Path(home)
    details = []
    warnings = []
    passed = True

    known, entry = install_mcp.read_user_mcp_entry("codegraph")
    if not known:
        details.append("unknown: the user MCP configuration could not be read")
    elif entry is None:
        line = "no codegraph registration; run `superclaude install`"
        details.append(line)
        warnings.append(line)
    else:
        command = entry.get("command")
        resolved = (
            shutil.which(command) if isinstance(command, str) and command else None
        )
        if resolved is None:
            passed = False
            details.append(
                f"registered command {command!r} is not an executable file; "
                "run `superclaude install`"
            )
        else:
            try:
                _, out = install_mcp._run_argv([resolved, "--version"], 10)
                version = out.strip()
            except Exception:
                version = ""
            if version != install_codegraph.VERSION:
                details.append(
                    f"registered codegraph prints {version or 'no version'}, the "
                    f"pin is {install_codegraph.VERSION}; run `superclaude install`"
                )

    try:
        settings = json.loads((home / ".claude/settings.json").read_text("utf-8"))
    except (OSError, ValueError):
        settings = {}
    if any("codegraph prompt-hook" in c for c in _hook_commands(settings)):
        details.append(
            "a `codegraph prompt-hook` command is registered in ~/.claude/settings.json "
            "(upstream's own installer wrote it; IronClaude does not use it)"
        )
    try:
        if "<!-- CODEGRAPH_START -->" in (home / ".claude/CLAUDE.md").read_text(
            "utf-8"
        ):
            details.append(
                "~/.claude/CLAUDE.md has a <!-- CODEGRAPH_START --> block from "
                "upstream's installer; `superclaude install` replaces that file"
            )
    except (OSError, ValueError):
        pass

    try:
        details.append(install_mcp.codegraph_ready_line())
    except Exception as exc:
        details.append(
            f"Ready for Serena retirement: no (check failed: {type(exc).__name__})"
        )
    return {
        "name": "codegraph MCP registration",
        "passed": passed,
        "details": details,
        "warnings": warnings,
    }


def _check_retired_mcp() -> Dict[str, Any]:
    """Warn (never fail) when a retired MCP registration is still present."""
    try:
        from .install_retired_mcp import doctor_warning

        warning = doctor_warning()
    except Exception as exc:
        return {
            "name": "Retired MCP registrations (warning: check skipped)",
            "passed": True,
            "details": [f"Could not check: {type(exc).__name__}"],
        }
    if warning:
        return {
            "name": "Retired MCP registrations (warning: legacy registration present)",
            "passed": True,
            "details": [warning],
        }
    return {
        "name": "Retired MCP registrations",
        "passed": True,
        "details": ["No legacy registration to retire"],
    }


def _check_pytest_plugin() -> Dict[str, Any]:
    """
    Check if pytest plugin is loaded

    Returns:
        Check result dict
    """
    try:
        import pytest

        # Try to get pytest config
        try:
            config = pytest.Config.fromdictargs({}, [])
            plugins = config.pluginmanager.list_plugin_distinfo()

            # Check if superclaude plugin is loaded
            superclaude_loaded = any(
                "superclaude" in str(plugin[0]).lower() for plugin in plugins
            )

            if superclaude_loaded:
                return {
                    "name": "pytest plugin loaded",
                    "passed": True,
                    "details": ["SuperClaude pytest plugin is active"],
                }
            else:
                return {
                    "name": "pytest plugin loaded",
                    "passed": False,
                    "details": ["SuperClaude plugin not found in pytest plugins"],
                }
        except Exception as e:
            return {
                "name": "pytest plugin loaded",
                "passed": False,
                "details": [f"Could not check pytest plugins: {e}"],
            }

    except ImportError:
        return {
            "name": "pytest plugin loaded",
            "passed": False,
            "details": ["pytest not installed"],
        }


def _check_agents_installed() -> Dict[str, Any]:
    """
    Check if agents are installed

    Returns:
        Check result dict
    """
    agents_dir = Path("~/.claude/agents").expanduser()

    if not agents_dir.exists():
        return {
            "name": "Agents installed",
            "passed": True,  # Optional, so pass
            "details": ["No agents installed (run 'superclaude install')"],
        }

    agents = [f.stem for f in agents_dir.glob("*.md") if f.name != "README.md"]

    if agents:
        return {
            "name": "Agents installed",
            "passed": True,
            "details": [f"{len(agents)} agent(s) installed"],
        }
    else:
        return {
            "name": "Agents installed",
            "passed": True,  # Optional
            "details": ["No agents installed (run 'superclaude install')"],
        }


def _check_skills_installed(
    skills_dir: Optional[Path] = None,
    commands_dir: Optional[Path] = None,
    direct_folders: Iterable[str] = (),
) -> Dict[str, Any]:
    """Check installed skills and resolve command activation dependencies.

    ``direct_folders`` are skill folders that replace a command file; they are
    required once any ``/sc:`` command is installed.
    """
    if skills_dir is None:
        skills_dir = Path.home() / ".claude" / "skills"
    if commands_dir is None:
        commands_dir = Path.home() / ".claude" / "commands" / "sc"

    # Find skills (directories with SKILL.md or implementation.md)
    skills = []
    if skills_dir.exists():
        for item in skills_dir.iterdir():
            if item.is_dir() and any(
                (item / m).exists()
                for m in ("SKILL.md", "skill.md", "implementation.md")
            ):
                skills.append(item.name)
    skills.sort()

    required_skills = set()
    unreadable = []
    if commands_dir.exists():
        for command_path in commands_dir.glob("*.md"):
            try:
                required_skills.update(skill_activation_targets(command_path))
            except (OSError, ValueError):
                # No permission, broken link or not UTF-8: name the file.
                unreadable.append(str(command_path))

    if commands_dir.exists() and any(commands_dir.glob("*.md")):
        required_skills.update(direct_folders)

    installed = set(skills)
    unresolved = sorted(
        target
        for target in required_skills
        if target not in installed and target.replace(":", "-", 1) not in installed
    )
    if unreadable:
        line = "Could not read command file(s): " + ", ".join(sorted(unreadable))
        details = [line]
        if unresolved:
            details.append(
                "Missing command-required skill(s): " + ", ".join(unresolved)
            )
        return {
            "name": "Skills installed",
            "passed": False,
            "details": details,
            "warnings": [line],
        }

    if unresolved:
        return {
            "name": "Skills installed",
            "passed": False,
            "details": ["Missing command-required skill(s): " + ", ".join(unresolved)],
        }

    if skills:
        return {
            "name": "Skills installed",
            "passed": True,
            "details": [f"{len(skills)} skill(s) installed: {', '.join(skills)}"],
        }

    return {
        "name": "Skills installed",
        "passed": True,  # Optional when no installed command requires one
        "details": ["No skills installed (optional)"],
    }


def _check_configuration() -> Dict[str, Any]:
    """
    Check SuperClaude configuration

    Returns:
        Check result dict
    """
    # Check if package is importable
    try:
        import superclaude

        version = superclaude.__version__

        return {
            "name": "Configuration",
            "passed": True,
            "details": [f"SuperClaude {version} installed correctly"],
        }
    except ImportError as e:
        return {
            "name": "Configuration",
            "passed": False,
            "details": [f"Could not import superclaude: {e}"],
        }
