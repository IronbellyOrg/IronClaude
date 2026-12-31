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


def launch_route(
    model: str,
    environment: Mapping,
    role: str,
    agent_dirs: Sequence[Path] | None = None,
) -> dict:
    """How ``model`` is started in ``environment``, an entry of the model list.

    A ``launch`` map that has the model names its short name. A map without it cannot
    start it. An empty map means every model needs its own agent file, looked for in the
    project agents folder and then the user's.
    """
    aliases = environment.get("launch") or {}
    if model in aliases:
        return {"kind": "alias", "name": aliases[model], "reason": None}
    if aliases:
        return {"kind": "none", "name": None, "reason": "no_alias"}
    name = agent_for(role, model)
    folders = agent_dirs
    if folders is None:
        folders = [Path(".claude") / "agents", Path.home() / ".claude" / "agents"]
    if any((folder / f"{name}.md").is_file() for folder in folders):
        return {"kind": "agent", "name": name, "reason": None}
    return {"kind": "none", "name": None, "reason": "agent_file_missing"}
