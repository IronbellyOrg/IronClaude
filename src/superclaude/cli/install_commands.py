"""
Command Installation

Installs SuperClaude slash commands to ~/.claude/commands/sc/ directory.
"""

from pathlib import Path
from typing import List, Tuple

from .install_keep import same_content, save_and_replace

_EXCLUDE_FILES = {"README.md"}


def install_commands(target_path: Path = None, force: bool = False) -> Tuple[bool, str]:
    """
    Install all SuperClaude commands to Claude Code

    Args:
        target_path: Target installation directory (default: ~/.claude/commands/sc)
        force: Force reinstall if commands exist

    Returns:
        Tuple of (success: bool, message: str)
    """
    # Default to ~/.claude/commands/sc to maintain /sc: namespace
    if target_path is None:
        target_path = Path.home() / ".claude" / "commands" / "sc"

    # Get command source directory
    command_source = _get_commands_source()

    if not command_source or not command_source.exists():
        return False, f"Command source directory not found: {command_source}"

    # Create target directory
    target_path.mkdir(parents=True, exist_ok=True)

    # Get all command files
    command_files = [
        f for f in sorted(command_source.glob("*.md")) if f.name not in _EXCLUDE_FILES
    ]

    if not command_files:
        return False, f"No command files found in {command_source}"

    installed_commands = []
    skipped_commands = []
    failed_commands = []
    stale_commands = []
    backed_up = []

    for command_file in command_files:
        target_file = target_path / command_file.name
        command_name = command_file.stem

        # Check if already exists
        if target_file.exists() and not force:
            skipped_commands.append(command_name)
            if not same_content(command_file, target_file):
                stale_commands.append(command_name)
            continue

        error = save_and_replace(command_file, target_file, backed_up, Exception)
        if error is None:
            installed_commands.append(command_name)
        else:
            failed_commands.append(f"{command_name}: {error}")

    # Build result message
    messages = []

    if installed_commands:
        messages.append(f"✅ Installed {len(installed_commands)} commands:")
        for cmd in installed_commands:
            messages.append(f"   - /{cmd}")

    if skipped_commands:
        messages.append(
            f"\n⚠️  Skipped {len(skipped_commands)} existing commands (use --force to reinstall):"
        )
        for cmd in skipped_commands:
            messages.append(f"   - /{cmd}")

        if stale_commands:
            messages.append(
                f"\n⚠️  {len(stale_commands)} kept command(s) differ from this version "
                "and were NOT updated (run with --force or `superclaude update` to "
                "refresh; a differing file is saved as <name>.bak.<time> first):"
            )
            for cmd in stale_commands:
                messages.append(f"   - /{cmd}")

    if backed_up:
        messages.append(
            f"\n💾 Saved {len(backed_up)} changed command(s) before overwriting:"
        )
        for path in backed_up:
            messages.append(f"   - {path}")

    if failed_commands:
        messages.append(f"\n❌ Failed to install {len(failed_commands)} commands:")
        for fail in failed_commands:
            messages.append(f"   - {fail}")

    if not installed_commands and not skipped_commands and not failed_commands:
        return False, "No commands were installed"

    messages.append(f"\n📁 Installation directory: {target_path}")
    messages.append("\n💡 Tip: Restart Claude Code to use the new commands")

    success = len(failed_commands) == 0
    return success, "\n".join(messages)


def _get_commands_source() -> Path:
    """
    Get source directory for commands

    Commands are stored in package_root/commands/, in an installed package and in
    a source checkout alike.

    Returns:
        Path to commands source directory
    """
    # superclaude/ when installed, src/superclaude/ in dev
    return Path(__file__).resolve().parent.parent / "commands"


def list_available_commands() -> List[str]:
    """
    List all available commands

    Returns:
        List of command names
    """
    command_source = _get_commands_source()

    if not command_source.exists():
        return []

    commands = []
    for file in command_source.glob("*.md"):
        if file.name not in _EXCLUDE_FILES:
            commands.append(file.stem)

    return sorted(commands)


def list_installed_commands(commands_dir: "Path | None" = None) -> List[str]:
    """
    List installed commands in one folder

    Args:
        commands_dir: The folder to read. Without it, ~/.claude/commands/sc/
            is read. A folder that does not exist gives an empty list.

    Returns:
        List of installed command names
    """
    if commands_dir is None:
        commands_dir = Path.home() / ".claude" / "commands" / "sc"

    if not commands_dir.exists():
        return []

    installed = []
    for file in commands_dir.glob("*.md"):
        if file.name not in _EXCLUDE_FILES:
            installed.append(file.stem)

    return sorted(installed)
