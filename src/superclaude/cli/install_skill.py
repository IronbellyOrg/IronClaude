"""
Skill Installation Command

Installs SuperClaude skills to ~/.claude/skills/ directory.
"""

import os
import shutil
import sys
import tempfile
from pathlib import Path
from typing import List, Optional, Tuple


def install_skill_command(
    skill_name: str, target_path: Path, force: bool = False
) -> Tuple[bool, str]:
    """
    Install a skill to target directory

    Args:
        skill_name: Name of skill to install (e.g., 'confidence-check')
        target_path: Target installation directory
        force: Force reinstall if skill exists

    Returns:
        Tuple of (success: bool, message: str)
    """
    # Get skill source directory
    skill_source = _get_skill_source(skill_name)

    if not skill_source:
        return False, f"Skill '{skill_name}' not found"

    if not skill_source.exists():
        return False, f"Skill source directory not found: {skill_source}"

    skill_target = target_path / skill_name

    # A link or a plain file at the skill's place is the user's own: it is never followed and
    # never replaced. is_symlink() comes first because exists() is False for a dangling link.
    is_link = skill_target.is_symlink()
    present = skill_target.exists()
    if (is_link and not present) or (
        present and force and (is_link or not skill_target.is_dir())
    ):
        return (
            False,
            f"Skill '{skill_name}' at {skill_target} is a link or a file, not a folder; "
            "left untouched. Remove it yourself to install the shipped copy.",
        )

    # Check if skill already installed
    if present and not force:
        return (
            False,
            f"Skill '{skill_name}' already installed (use --force to reinstall)",
        )

    # Create target directory
    target_path.mkdir(parents=True, exist_ok=True)

    # Copy next to the target, then swap by rename, so a failed copy or swap leaves the
    # installed skill in place (the pattern of install_codegraph.py).
    try:
        temp = Path(tempfile.mkdtemp(prefix=".install-", dir=target_path))
    except OSError as e:
        return False, f"Failed to install skill: {e}"
    new, old = temp / "new", temp / "old"

    try:
        # The installed package ships compiled caches whose bytes change on every package
        # reinstall; copying them made a second update change ~/.claude (issue 1535).
        shutil.copytree(
            skill_source,
            new,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
        )
        if skill_target.exists():
            os.rename(skill_target, old)
        os.rename(new, skill_target)
    except BaseException as e:
        err = e
        # Decide by what is on disk: the old copy goes back when the swap did not finish.
        if old.exists() and not skill_target.exists():
            try:
                os.rename(old, skill_target)
            except OSError:
                pass
            except BaseException as again:
                # A second Ctrl-C while the old copy goes back: still report it below.
                err = again
        kept = ""
        if old.exists():
            kept = f"The previous copy is at {old}"
        else:
            shutil.rmtree(temp, ignore_errors=True)
        # Ctrl-C and the like: report, then let it through
        if not isinstance(err, Exception):
            if kept:
                print(kept, file=sys.stderr)
            raise err
        return False, f"Failed to install skill: {err}" + (f". {kept}" if kept else "")

    shutil.rmtree(temp, ignore_errors=True)
    # A read-only folder inside the old copy survives the removal: name what is left.
    kept = f". The previous copy is at {old}" if old.exists() else ""
    return True, f"Skill '{skill_name}' installed successfully to {skill_target}{kept}"


def _get_skill_source(skill_name: str) -> Optional[Path]:
    """
    Get source directory for skill

    Skills are stored in:
        src/superclaude/skills/{skill_name}/

    Args:
        skill_name: Name of skill

    Returns:
        Path to skill source directory
    """
    # Only the name of a shipped skill is accepted: "..", ".", an empty name, a full path
    # or a name with a slash would aim the delete of --force outside the skill's own folder.
    if skill_name not in list_available_skills():
        return None

    package_root = Path(__file__).resolve().parent.parent
    skill_dirs: List[Path] = []

    def _candidate_paths(base: Path) -> List[Path]:
        if not base.exists():
            return []
        normalized = skill_name.replace("-", "_")
        return [
            base / skill_name,
            base / normalized,
        ]

    # Packaged skills (src/superclaude/skills/…)
    skill_dirs.extend(_candidate_paths(package_root / "skills"))

    # Repository root skills/ when running from source checkout
    repo_root = package_root.parent  # -> src/
    if repo_root.name == "src":
        project_root = repo_root.parent
        skill_dirs.extend(_candidate_paths(project_root / "skills"))

    for candidate in skill_dirs:
        if _is_valid_skill_dir(candidate):
            return candidate

    return None


def _is_valid_skill_dir(path: Path) -> bool:
    """Return True if directory looks like a SuperClaude skill payload."""
    if not path or not path.exists() or not path.is_dir():
        return False

    manifest_files = {"SKILL.md", "skill.md", "implementation.md"}
    if any((path / manifest).exists() for manifest in manifest_files):
        return True

    # Otherwise check for any content files (ts/py/etc.)
    for item in path.iterdir():
        if item.is_file() and item.suffix in {".ts", ".js", ".py", ".json"}:
            return True
    return False


def list_available_skills() -> list[str]:
    """
    List all available skills

    Returns:
        List of skill names
    """
    package_root = Path(__file__).resolve().parent.parent
    candidate_dirs = [
        package_root / "skills",
    ]

    repo_root = package_root.parent
    if repo_root.name == "src":
        candidate_dirs.append(repo_root.parent / "skills")

    skills: List[str] = []
    seen: set[str] = set()

    for base in candidate_dirs:
        if not base.exists():
            continue
        for item in base.iterdir():
            if not item.is_dir() or item.name.startswith("_"):
                continue
            if not _is_valid_skill_dir(item):
                continue

            # Prefer kebab-case names as canonical
            canonical = item.name.replace("_", "-")
            if canonical not in seen:
                seen.add(canonical)
                skills.append(canonical)

    skills.sort()
    return skills
