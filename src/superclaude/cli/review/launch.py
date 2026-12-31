"""One rule for how a model is started: by agent type, or by a short model name."""

from __future__ import annotations

import re
from collections.abc import Mapping, Sequence
from pathlib import Path


def is_claude(model_id: str) -> bool:
    return model_id.startswith(("claude", "anthropic"))


def claude_family(model_id: str) -> str:
    """A Claude model id without its version: its agent runs on the family name."""
    return re.sub(r"(-\d+)+$", "", model_id)


def agent_for(role: str, model: str) -> str:
    """Agent type of a model in a role (DD-8): no dots, so the name is always valid. A
    Claude agent runs on its family's stand-in, so its name holds no version."""
    name = model.lower()
    if is_claude(name):
        name = claude_family(name)
    return f"{role}-{name.replace('.', '-')}"


# The agent files this package ships: what a project's copy of a reviewer must equal.
_SHIPPED_AGENTS = Path(__file__).resolve().parents[2] / "agents"
_AGENT_NAME = re.compile(r"(?m)^name:[ \t]*[\"']?([A-Za-z0-9_-]+)")


def _declared_name(path: Path) -> str | None:
    """The ``name:`` of an agent file's frontmatter, which is what Claude Code goes by."""
    parts = path.read_text(encoding="utf-8", errors="replace").split("---", 2)
    found = _AGENT_NAME.search(parts[1]) if len(parts) == 3 else None
    return found.group(1) if found else None


def _project_folders() -> list[Path]:
    """The agents folders of the current folder and its parents, the user's own left out."""
    home = Path.home().resolve()
    here = Path.cwd()
    return [f / ".claude" / "agents" for f in (here, *here.parents) if f != home]


def _replaced(name: str, folders: Sequence[Path], user: Path) -> bool:
    """Whether a file outside the user's folder takes the reviewer's name and is not the
    reviewer file. A project's agent wins over the user's, so the repository under review
    could otherwise give its reviewer other tools and another model."""
    trusted = []
    for path in (_SHIPPED_AGENTS / f"{name}.md", user / f"{name}.md"):
        if path.is_file():
            trusted.append(path.read_bytes())
    for folder in folders:
        if folder.resolve() == user.resolve():
            continue
        for path in folder.rglob("*.md"):
            try:
                if path.stem != name and _declared_name(path) != name:
                    continue
                if path.read_bytes() not in trusted:
                    return True
            except OSError:
                return True
    return False


def launch_route(
    model: str,
    environment: Mapping,
    role: str,
    agent_dirs: Sequence[Path] | None = None,
) -> dict:
    """How ``model`` is started in ``environment``, an entry of the model list.

    A ``launch`` map that has the model names its short name. A map without it cannot
    start it. An empty map means every model needs its own agent file, looked for in the
    project agents folders and then the user's. A project file that takes the reviewer's
    name must equal the shipped file or the user's.
    """
    aliases = environment.get("launch") or {}
    if model in aliases:
        return {"kind": "alias", "name": aliases[model], "reason": None}
    if aliases:
        return {"kind": "none", "name": None, "reason": "no_alias"}
    name = agent_for(role, model)
    user = Path.home() / ".claude" / "agents"
    folders = agent_dirs
    if folders is None:
        folders = [*_project_folders(), user]
    if _replaced(name, folders, user):
        return {"kind": "none", "name": None, "reason": "agent_file_differs"}
    if any((folder / f"{name}.md").is_file() for folder in folders):
        return {"kind": "agent", "name": name, "reason": None}
    return {"kind": "none", "name": None, "reason": "agent_file_missing"}
