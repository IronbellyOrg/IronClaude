"""One rule for how a model is started: by agent type, or by a short model name."""

from __future__ import annotations

import os
import re
import stat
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


# The block as Claude Code may read it: it ends at the first `---`, wherever that stands,
# and U+FEFF counts as a space.
_LOOSE_BLOCK = re.compile(r"\A---[\s\ufeff]*\n([\s\S]*?)---")

# Characters that readers of a file disagree on. PyYAML and `str.splitlines` break a line
# at some of them where a YAML 1.2 reader does not, and some readers drop a U+FEFF that
# starts a later line.
_UNSURE_CHARS = re.compile("[\x0b\x0c\x1c-\x1e\x85\u2028\u2029\ufeff]")

_MAX_AGENT_BYTES = 1024 * 1024
# files and folders walked under one agents folder
_MAX_AGENT_ENTRIES = 2000


def _declares(content: bytes, name: str) -> bool | None:
    """Whether an agent file's frontmatter gives ``name``, which is what Claude Code goes
    by; None when that cannot be told. The block is read by whole lines and as Claude
    Code may read it, and either reading counts. With a character of ``_UNSURE_CHARS``
    in a file that opens a block, not reading the name proves nothing."""
    try:
        text = content.decode("utf-8-sig")
    except UnicodeDecodeError:
        return None
    by_lines = _lines_give(text.splitlines(), name)
    # without a closing mark the pattern cannot match, and trying it takes quadratic time
    loose = _LOOSE_BLOCK.match(text) if text.find("---", 3) != -1 else None
    by_pattern = _block_gives(loose.group(1), name) if loose else False
    if by_lines or by_pattern:
        return True
    unsure = text.lstrip().startswith("---") and _UNSURE_CHARS.search(text)
    return None if unsure or None in (by_lines, by_pattern) else False


def _lines_give(lines: list[str], name: str) -> bool | None:
    """``_declares`` for the block between two lines that are `---`."""
    start = next((i for i, line in enumerate(lines) if line.strip()), None)
    if start is None or lines[start].strip() != "---":
        return False
    end = next(
        (i for i in range(start + 1, len(lines)) if lines[i].rstrip() == "---"), None
    )
    if end is None:
        return None
    return _block_gives("\n".join(lines[start + 1 : end]), name)


def _block_gives(block: str, name: str) -> bool | None:
    """Whether a frontmatter block gives ``name``; None when that cannot be told."""
    whole = _mapping_gives(block, name)
    # PyYAML takes a quoted or bracketed value that goes on at the start of a line, a
    # YAML 1.2 reader does not. Claude Code may then retry the block with other quoting
    # and read a `name:` line out of that value, so each unindented entry is read alone.
    # one break at a time: a `+` here takes quadratic time on a long run of breaks
    entries = re.split(r"[\r\n](?=[^ \t\r\n:])", block)
    if any(
        _mapping_gives(entry, name)
        for entry in entries
        if "name" in entry or "\\" in entry  # an escaped key has a backslash
    ):
        return True
    return whole


def _mapping_gives(block: str, name: str) -> bool | None:
    """``_block_gives`` for one reading of ``block`` as YAML."""
    try:
        data = yaml.load(block, Loader=_OneKeyLoader)
    # PyYAML also lets KeyError, IndexError and AttributeError out on a tagged value
    except Exception:
        return None
    if data is None:
        return False
    # a key that is not text here may be text to another reader: `!!binary` gives bytes
    if not isinstance(data, dict) or not all(isinstance(key, str) for key in data):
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
    """The agent files under ``folder``, linked folders included. Raises OSError, also
    past the bound on files and folders: a linked folder may hold a huge tree."""
    if not folder.is_dir():
        return
    seen: set[str] = set()
    walked = 0
    pending = [folder]
    while pending:
        here = pending.pop()
        real = os.path.realpath(here)
        if real in seen:  # a link back to a folder already read
            continue
        seen.add(real)
        # one entry at a time, so that one huge folder is not listed in full
        with os.scandir(here) as entries:
            for entry in entries:
                walked += 1
                if walked > _MAX_AGENT_ENTRIES:
                    raise OSError(f"too many files and folders under {folder}")
                if entry.is_dir():
                    pending.append(Path(entry.path))
                elif entry.name.lower().endswith(".md"):
                    yield Path(entry.path)


def _trusted(filename: str, user: Path) -> list[bytes]:
    """The shipped file of that name and the user's own."""
    paths = (_SHIPPED_AGENTS / filename, user / filename)
    return [path.read_bytes() for path in paths if path.is_file()]


def _read_project_file(path: Path) -> bytes | None:
    """The bytes of a regular file of at most 1 MiB; None for a larger file and for
    anything else, which is not opened. Raises OSError."""
    if not stat.S_ISREG(path.stat().st_mode):
        return None
    with path.open("rb") as handle:
        content = handle.read(_MAX_AGENT_BYTES + 1)
    return None if len(content) > _MAX_AGENT_BYTES else content


def _replaced(name: str, folders: Sequence[Path], user: Path) -> bool:
    """Whether a file outside the user's folder may take the reviewer's name and is not
    the reviewer file. A project's agent wins over the user's, so the repository under
    review could otherwise give its reviewer other tools and another model. A file that
    cannot be read safely counts, unless it equals the shipped or user file of its name;
    one that is no regular file, or is over 1 MiB, always counts."""
    try:
        own = _trusted(f"{name}.md", user)
        for folder in folders:
            if folder.resolve() == user.resolve():
                continue
            for path in _agent_files(folder):
                content = _read_project_file(path)
                if content is None:
                    return True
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

    A ``launch`` map that has the model names its short name, which starts the ``role``
    agent. A map without it cannot start it. An empty map means every model needs its own
    agent file, looked for in the project agents folders and then the user's. On either
    route a project file that takes the started agent's name, or may take it, stops the
    start unless it equals a shipped or user file.
    """
    aliases = environment.get("launch") or {}
    if aliases and model not in aliases:
        return {"kind": "none", "name": None, "reason": "no_alias"}
    name = role if aliases else agent_for(role, model)
    user = Path.home() / ".claude" / "agents"
    folders = agent_dirs
    if folders is None:
        folders = [*_project_folders(), user]
    if _replaced(name, folders, user):
        return {"kind": "none", "name": None, "reason": "agent_file_differs"}
    if aliases:
        return {"kind": "alias", "name": aliases[model], "reason": None}
    if any((folder / f"{name}.md").is_file() for folder in folders):
        return {"kind": "agent", "name": name, "reason": None}
    return {"kind": "none", "name": None, "reason": "agent_file_missing"}
