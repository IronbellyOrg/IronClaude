"""One rule for how a model is started: by agent type, or by a short model name."""

from __future__ import annotations

import os
import re
from collections.abc import Iterator, Mapping, Sequence
from pathlib import Path

import yaml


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


# The agent files this package ships: what a project's copy of an agent may equal.
_SHIPPED_AGENTS = Path(__file__).resolve().parents[2] / "agents"


class _OneKeyLoader(yaml.SafeLoader):
    """A safe loader that refuses a key given twice: readers disagree on which one wins."""


def _one_key_mapping(loader: yaml.SafeLoader, node: yaml.MappingNode) -> dict:
    seen: list = []
    for key_node, _value in node.value:
        key = loader.construct_object(key_node, deep=True)
        if key in seen:
            raise yaml.constructor.ConstructorError(
                None, None, "a key is given twice", key_node.start_mark
            )
        seen.append(key)
    return loader.construct_mapping(node, deep=True)


_OneKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _one_key_mapping
)


def _declares(content: bytes, name: str) -> bool | None:
    """Whether an agent file's frontmatter gives ``name``, which is what Claude Code goes
    by; None when that cannot be told."""
    try:
        lines = content.decode("utf-8-sig").splitlines()
    except UnicodeDecodeError:
        return None
    start = next((i for i, line in enumerate(lines) if line.strip()), None)
    if start is None or lines[start].strip() != "---":
        return False
    end = next(
        (i for i in range(start + 1, len(lines)) if lines[i].rstrip() == "---"), None
    )
    if end is None:
        return None
    try:
        data = yaml.load("\n".join(lines[start + 1 : end]), Loader=_OneKeyLoader)
    except (yaml.YAMLError, ValueError, TypeError, RecursionError):
        return None
    if data is None:
        return False
    if not isinstance(data, dict):
        return None
    declared = data.get("name")
    if declared is None:
        return False
    if not isinstance(declared, str):
        return None
    return declared.strip().casefold() == name.casefold()


def _project_folders() -> list[Path]:
    """The agents folders of the current folder and its parents, the user's own left out."""
    home = Path.home().resolve()
    here = Path.cwd()
    return [f / ".claude" / "agents" for f in (here, *here.parents) if f != home]


def _agent_files(folder: Path) -> Iterator[Path]:
    """The agent files under ``folder``, linked folders included. Raises OSError."""

    def stop(error: OSError) -> None:
        raise error

    if not folder.is_dir():
        return
    seen: set[str] = set()
    for root, dirs, files in os.walk(folder, onerror=stop, followlinks=True):
        real = os.path.realpath(root)
        if real in seen:  # a link back to a folder already read
            dirs.clear()
            continue
        seen.add(real)
        for name in files:
            if name.lower().endswith(".md"):
                yield Path(root) / name


def _trusted(filename: str, user: Path) -> list[bytes]:
    """The shipped file of that name and the user's own."""
    paths = (_SHIPPED_AGENTS / filename, user / filename)
    return [path.read_bytes() for path in paths if path.is_file()]


def _replaced(name: str, folders: Sequence[Path], user: Path) -> bool:
    """Whether a file outside the user's folder may take the reviewer's name and is not
    the reviewer file. A project's agent wins over the user's, so the repository under
    review could otherwise give its reviewer other tools and another model. A file that
    cannot be read safely counts, unless it equals the shipped or user file of its name."""
    try:
        own = _trusted(f"{name}.md", user)
        for folder in folders:
            if folder.resolve() == user.resolve():
                continue
            for path in _agent_files(folder):
                content = path.read_bytes()
                if content in own:
                    continue
                if path.stem.casefold() == name.casefold():
                    return True
                declared = _declares(content, name)
                if declared:
                    return True
                if declared is None and content not in _trusted(path.name, user):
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
    name, or may take it, stops the start unless it equals a shipped or user file.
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
