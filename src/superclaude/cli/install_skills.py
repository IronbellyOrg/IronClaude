"""
Batch Skill Installation

Installs all SuperClaude skills to ~/.claude/skills/ directory.
Wraps the single-skill installer for batch operation during `superclaude install`.

Skills whose directory name starts with "sc-" and have a corresponding
slash command (e.g. a hypothetical bare "sc-foo" → commands/foo.md) are
served via /sc:<name> commands and are NOT installed as separate skills,
to avoid duplicate autocomplete entries. A command that explicitly activates
its matching skill is not self-contained, so that skill remains installed.

IMPORTANT (protocol-skill install policy): the project's protocol skills are
named "sc-<command>-protocol" (e.g. sc-reflect-protocol, backing commands/reflect.md).
These are INTENTIONALLY installed standalone, because each /sc:<command> command
activates its skill by name via `> Skill sc:<command>-protocol`; if they were
treated as command-backed and removed, that activation would break. The match
below therefore strips ONLY the "sc-" prefix and MUST NOT be generalized to also
strip a "-protocol" suffix — doing so would sweep every existing protocol skill
into the served-by-command removal path. See tests/unit/test_cli_install.py for
the regression guard that locks this behavior.
"""

import re
import shlex
from pathlib import Path
from typing import List, Tuple

from .install_skill import (
    _get_skill_source,
    install_skill_command,
    list_available_skills,
)

_SKILL_ACTIVATION_RE = re.compile(
    r"^\s*>?\s*Skill\s+([A-Za-z0-9:_-]+)\s*$", re.MULTILINE
)


def skill_activation_targets(command_path: Path) -> set[str]:
    """Return the skills explicitly activated by a command file."""
    return set(_SKILL_ACTIVATION_RE.findall(command_path.read_text(encoding="utf-8")))


def declared_name(skill_dir: Path) -> str | None:
    """The frontmatter ``name:`` of the skill in ``skill_dir``; None when unreadable."""
    try:
        text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    except (OSError, ValueError):
        return None
    found = re.search(r"^name:[ \t]*(\S+)[ \t]*$", text, re.MULTILINE)
    return found.group(1) if found else None


def direct_skills() -> dict[str, str]:
    """``<name>`` -> folder for each shipped skill that is typed as ``/sc:<name>``.

    Such a skill has no command file; its ``name:`` is ``sc:<name>``.
    """
    found = {}
    for folder in list_available_skills():
        source = _get_skill_source(folder)
        name = declared_name(source) if source else None
        if name and name.startswith("sc:") and not name.endswith("-protocol"):
            found[name[len("sc:") :]] = folder
    return found


def _has_corresponding_command(skill_name: str) -> bool:
    """Check if an sc-* skill is fully served by a matching slash command.

    For example, a bare skill "sc-foo" has a command if
    src/superclaude/commands/foo.md exists. A command that activates the skill
    by name is only an entry point, so the backing skill must remain installed.

    Note: this strips ONLY the "sc-" prefix. Protocol skills named
    "sc-<command>-protocol" therefore do NOT match commands/<command>.md and
    are correctly installed standalone (their /sc: command activates them by
    name). Do NOT add "-protocol" stripping here — see module docstring.
    """
    if not skill_name.startswith("sc-"):
        return False
    cmd_name = skill_name[3:]  # strip "sc-" prefix only (NOT a "-protocol" suffix)
    package_root = Path(__file__).resolve().parent.parent
    command_path = package_root / "commands" / f"{cmd_name}.md"
    return command_path.exists() and skill_name not in skill_activation_targets(
        command_path
    )


def install_all_skills(
    target_path: Path = None, force: bool = False
) -> Tuple[bool, str]:
    """
    Install all available SuperClaude skills to Claude Code

    Args:
        target_path: Target installation directory (default: ~/.claude/skills)
        force: Force reinstall if skills exist

    Returns:
        Tuple of (success: bool, message: str)
    """
    if target_path is None:
        target_path = Path.home() / ".claude" / "skills"

    available = list_available_skills()

    if not available:
        return False, "Nothing installed: no skills found in the package"

    installed = []
    skipped = []
    failed = []
    served_by_command = []
    older_copies = {}

    for skill_name in available:
        skill_target = target_path / skill_name
        # is_symlink() comes first because exists() is False for a dangling link.
        is_link = skill_target.is_symlink()
        present = skill_target.exists()

        # Skip sc-* skills that have a corresponding /sc: command
        if _has_corresponding_command(skill_name):
            served_by_command.append(skill_name)
            # An older installed copy is the user's to remove: it is named, never deleted.
            if is_link or present:
                older_copies[skill_name] = skill_target
            continue

        # A dangling link is not skipped: install_skill_command refuses it by name.
        if present and not force:
            skipped.append(skill_name)
            continue

        success, message = install_skill_command(
            skill_name=skill_name,
            target_path=target_path,
            force=force,
        )

        if success:
            installed.append(skill_name)
        else:
            failed.append(f"{skill_name}: {message}")

    messages = []

    if installed:
        messages.append(f"✅ Installed {len(installed)} skills:")
        for name in installed:
            messages.append(f"   - {name}")

    if served_by_command:
        messages.append(
            f"\n⏭️  {len(served_by_command)} skills served by /sc: commands (not installed as skills):"
        )
        for name in served_by_command:
            cmd_name = name[3:]  # strip "sc-" prefix
            messages.append(f"   - {name} → /sc:{cmd_name}")
            if name in older_copies:
                path = older_copies[name]
                messages.append(
                    f"     An older copy of {name} is still installed at {path}. "
                    f"Remove it yourself with: rm -r {shlex.quote(str(path))}"
                )

    if skipped:
        messages.append(
            f"\n⚠️  Skipped {len(skipped)} existing skills (use --force to reinstall):"
        )
        for name in skipped:
            messages.append(f"   - {name}")

    if failed:
        messages.append(f"\n❌ Failed to install {len(failed)} skills:")
        for fail in failed:
            messages.append(f"   - {fail}")

    if not installed and not skipped and not served_by_command and not failed:
        return True, "No skills to install"

    messages.append(f"\n📁 Installation directory: {target_path}")

    success = len(failed) == 0
    return success, "\n".join(messages)


def list_installed_skills() -> List[str]:
    """
    List skills installed in ~/.claude/skills/

    Returns:
        List of installed skill names
    """
    skills_dir = Path.home() / ".claude" / "skills"

    if not skills_dir.exists():
        return []

    installed = []
    for item in skills_dir.iterdir():
        if not item.is_dir() or item.name.startswith("_"):
            continue
        # Check for SKILL.md or skill.md as indicator
        if any((item / m).exists() for m in ("SKILL.md", "skill.md")):
            installed.append(item.name)

    return sorted(installed)
