"""One rule for how a model is started: by agent type, or by a short model name."""

from __future__ import annotations

import errno
import os
import re
import stat
from collections.abc import Iterator, Mapping, Sequence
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


# The agent files this package ships: what a project's copy of an agent may equal.
_SHIPPED_AGENTS = Path(__file__).resolve().parents[2] / "agents"


# The strict shape of an agent file's frontmatter. No YAML reader: readers disagree on a
# file, so only a shape that leaves one way to read the name is judged.
# a line that is not indented: `key:` or `key: value`, the key unquoted
_ENTRY = re.compile(r"([A-Za-z0-9_-]+):(?: +(.*))?")
# an indented line: its spaces, its list dashes and the rest
_NESTED = re.compile(r"( +)((?:-(?: +|$))*)(.*)")
# where a mapping key ends: a colon before a space, a tab or the end of the line
_COLON = re.compile(r":(?=[ \t]|$)")
_QUOTED = r""""(?:[^"\\]|\\.)*"|'(?:[^']|'')*'"""
# an item of a one-line `[...]` list: quoted, or plain words that open nothing
_ITEM = rf"""(?:{_QUOTED}|[^ \t,\[\]{{}}&*!|>'"#](?: *[^ \t,\[\]{{}}#])*)"""
# a value that ends on its line: no anchor, alias, tag, or quote or bracket left open
_VALUE = re.compile(
    rf"""(?:{_QUOTED}|\[ *(?:{_ITEM}(?: *, *{_ITEM})*(?: *,)? *)?\]|\{{ *\}}"""
    r"""|[^ \t&*!|>'"\[\]{},#].*)?"""
)
# in a plain item of a `[...]` list: what makes it a key or a value that YAML reads on
_ITEM_MARK = re.compile(r"^[?:](?: |$)|: +[&*!]")
# `|` or `>`, which makes the indented lines that follow plain text
_TEXT_MARK = re.compile(r"[|>][1-9+-]{0,2}")
_PLAIN_NAME = re.compile(r"[A-Za-z0-9_-]+")
# control characters but the tab (a lone CR among them), U+FEFF, and the line breaks
# that only some readers break at
_ODD = re.compile("[\x00-\x08\x0b-\x1f\x7f-\x9f\u2028\u2029\ufeff\ufffe\uffff]")
# a file that may hold frontmatter, whatever stands before the mark
_OPENS = re.compile(r"[\s\ufeff]*---")

_MAX_AGENT_BYTES = 1024 * 1024
# files and folders walked under one agents folder
_MAX_AGENT_ENTRIES = 2000


def _declared_name(content: bytes) -> str | None:
    """The name an agent file's frontmatter gives, which is what Claude Code goes by;
    "" for a file that opens no frontmatter, so gives none; None for a file outside the
    strict shape, whose name is not judged.

    The shape: the first line is `---` and a later line `---` closes the block, with no
    `---` anywhere between. A line that is not indented is `key:` or `key: value`, no
    key twice, and exactly one is `name:` with a plain name. Indented lines stand under
    a key with no value or a plain or `|` or `>` one. They are text under a plain or
    `|` or `>` value, also one that starts on the next line, and in a nested `|` or `>`
    block; elsewhere each is read like a line that is not indented. An empty line only
    stands in text, never under `name`."""
    try:
        text = content.decode("utf-8-sig")
    except UnicodeDecodeError:
        return None
    if not _OPENS.match(text):
        return ""
    lines = (line.removesuffix("\r") for line in text.split("\n"))
    if next(lines).rstrip(" \t") != "---":
        return None
    name = None
    keys: set[str] = set()
    maps: list[tuple[int, set[str]]] = []  # the open indented mappings, by column
    # what indented lines may hold: "text", "entries", nothing, or "open": a key with no
    # value and nothing below it yet
    under = None
    gap = False  # an empty line since that key
    block = None  # in a nested `|` or `>` block: its parent's column, its text's indent
    for line in lines:
        if line.rstrip(" \t") == "---":
            return None if gap else name
        # Claude Code ends the block at the first `---`, wherever it stands
        if "---" in line or _ODD.search(line):
            return None
        if block:
            depth = len(line) - len(line.lstrip(" "))
            if depth == len(line):
                continue
            column, indent = block
            if depth > column:
                if indent is None:
                    block[1] = indent = depth
                if depth >= indent:
                    continue
            block = None
        if under == "open":
            content = line.strip(" \t")
            if not line:
                gap = True
                continue
            if line.startswith(" "):
                if not content or content.startswith("#"):
                    continue
                if _opens_text(content):
                    under, gap = "text", False
                    continue
            if gap:
                return None
            under = "entries"
        # an empty line or an indented one is text here
        if under == "text" and (not line or line.startswith(" ")):
            continue
        if line.startswith(" "):
            if under != "entries":
                return None
            spaces, dashes, rest = _NESTED.fullmatch(line).groups()
            rest = rest.rstrip(" \t")
            if rest.startswith("#"):
                continue
            # a tab after a dash, or a key or value marked with `?` or `:`
            if re.match(r"[-?:](?:[ \t]|$)", rest):
                return None
            key = None
            # not for what opens a quote, a list or the like: that is judged whole
            if rest[:1] not in "\"'[]{},&*!|>#%@`" and (colon := _COLON.search(rest)):
                key = rest[: colon.start()].rstrip(" \t")
                rest = rest[colon.end() :].lstrip(" ")
                if _repeats(maps, len(spaces + dashes), bool(dashes), key):
                    return None
            # a mark alone on its line opens no block here: what its parent is, is not
            # followed, so the lines below are read one by one
            if _TEXT_MARK.fullmatch(rest) and (key is not None or dashes):
                column = (
                    len(spaces) + dashes.rindex("-")
                    if key is None
                    else len(spaces + dashes)
                )
                digit = rest.strip("|>+-")
                block = [column, column + int(digit) if digit else None]
                continue
            if rest.startswith("#") or _TEXT_MARK.fullmatch(rest) or _closed(rest):
                continue
            return None
        entry = _ENTRY.fullmatch(line)
        if entry is None or entry[1] in keys:
            return None
        key, value = entry[1], (entry[2] or "").rstrip(" \t")
        keys.add(key)
        maps.clear()
        if key == "name":
            if not _PLAIN_NAME.fullmatch(value):
                return None
            name, under = value, None
        elif not value:
            under = "open"
        elif _TEXT_MARK.fullmatch(value):
            under = "text"
        elif _closed(value):
            under = None if value[0] in "\"'[{" else "text"
        else:
            return None
    return None  # never closed


def _closed(value: str) -> bool:
    """Whether ``value`` ends on its line and holds no anchor, alias or tag."""
    if not _VALUE.fullmatch(value):
        return False
    if not value.startswith("["):
        return True
    return not any(
        item[0] not in "\"'" and _ITEM_MARK.search(item)
        for item in re.findall(_ITEM, value[1:-1])
    )


def _opens_text(content: str) -> bool:
    """Whether YAML reads an indented ``content`` below a key with no value as the start
    of text, not of a list or a mapping."""
    if _TEXT_MARK.fullmatch(content):
        return True
    return not (
        content[0] in "[]{},#&*!|>'\"%@`"
        or re.match(r"[-?:](?:[ \t]|$)", content)
        or _COLON.search(content)
    )


def _repeats(
    maps: list[tuple[int, set[str]]], column: int, new_item: bool, key: str
) -> bool:
    """Whether the indented mapping at ``column`` holds ``key`` already; a list dash
    starts a new mapping."""
    while maps and (maps[-1][0] > column or (new_item and maps[-1][0] == column)):
        maps.pop()
    if not maps or maps[-1][0] < column:
        maps.append((column, set()))
    if key in maps[-1][1]:
        return True
    maps[-1][1].add(key)
    return False


def _project_folders() -> list[Path]:
    """The agents folders of the current folder and its parents, the user's own left
    out, and of the main folder of a git worktree among them."""
    home = Path.home().resolve()
    here = Path.cwd()
    chain = (here, *here.parents)
    folders = [f / ".claude" / "agents" for f in chain if f != home]
    for top in chain:
        folders += [main / ".claude" / "agents" for main in _main_folders(top)]
    return folders


def _searched(user: Path) -> list[Path]:
    """Where an agent file is looked for: the project's folders, then the user's."""
    return [*_project_folders(), user]


def _mode(path: Path) -> int:
    """The type and mode of what ``path`` leads to, 0 when nothing is there. Raises
    OSError, for a looping link too."""
    try:
        return path.stat().st_mode
    except (FileNotFoundError, NotADirectoryError):
        return 0


def _pointer(path: Path) -> str:
    """The text of a `.git` file or a `commondir` file, trimmed as Claude Code trims it."""
    content = _read_project_file(path)
    if content is None:
        raise OSError(errno.EINVAL, "no regular file of at most 1 MiB", str(path))
    return os.fsdecode(content).strip().strip("\ufeff").strip()


def _main_folders(top: Path) -> list[Path]:
    """Where Claude Code also reads agents when ``top`` is a linked git worktree: the
    folder of the shared git folder `.git`, or else that git folder itself. Read from
    the `.git` file and `commondir` alone, so nothing of the repository runs."""
    pointer = top / ".git"
    mode = _mode(pointer)
    if not mode or stat.S_ISDIR(mode):
        return []
    found = re.search(r"^\s*gitdir:(.*)$", _pointer(pointer), re.MULTILINE)
    if not found:
        return []
    shared: set[Path] = set()
    for gitdir in _both(top / found[1].strip()):
        if _mode(gitdir / "commondir"):
            shared |= _both(gitdir / _pointer(gitdir / "commondir"))
    return [path.parent if path.name == ".git" else path for path in sorted(shared)]


def _both(path: Path) -> set[Path]:
    """``path`` with `..` taken as text and as the file system takes it: after a linked
    folder the two lead elsewhere, so both are read."""
    return {Path(os.path.normpath(path)), Path(os.path.realpath(path))}


def _agent_files(folder: Path) -> Iterator[Path]:
    """The agent files under ``folder``, linked folders included. Raises OSError, also
    past the bound on files and folders: a linked folder may hold a huge tree."""
    if not stat.S_ISDIR(_mode(folder)):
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


def refused_file(name: str, agent_dirs: Sequence[Path] | None = None) -> str | None:
    """The file or folder outside the user's folder that may take the agent name
    ``name`` and is not the agent file, or None when a start under that name may go on.
    A project's agent wins over the user's, so the repository under review could
    otherwise give its reviewer other tools and another model. A file outside the
    strict shape counts, unless it equals the shipped or user file of its name; one that
    is no regular file, or is over 1 MiB, always counts, and so does a file or folder
    that cannot be read. Any failure of this reading refuses, never raises."""
    at = "the agent folders"
    try:
        user = Path.home() / ".claude" / "agents"
        own = _trusted(f"{name}.md", user)
        for folder in agent_dirs if agent_dirs is not None else _searched(user):
            at = folder
            if folder.resolve() == user.resolve():
                continue
            for path in _agent_files(folder):
                content = _read_project_file(path)
                if content is None:
                    return str(path)
                if content in own:
                    continue
                if path.stem.casefold() == name.casefold():
                    return str(path)
                declared = _declared_name(content)
                if declared is None:
                    if content not in _trusted(path.name, user):
                        return str(path)
                elif declared.casefold() == name.casefold():
                    return str(path)
    except Exception as exc:  # whatever fails, the start must not go on
        return str(getattr(exc, "filename", None) or at)
    return None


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
    start unless it equals a shipped or user file; the route then names it in ``file``.
    """
    aliases = environment.get("launch") or {}
    if aliases and model not in aliases:
        return {"kind": "none", "name": None, "reason": "no_alias"}
    name = role if aliases else agent_for(role, model)
    if found := refused_file(name, agent_dirs):
        return {
            "kind": "none",
            "name": None,
            "reason": "agent_file_differs",
            "file": found,
        }
    if aliases:
        return {"kind": "alias", "name": aliases[model], "reason": None}
    folders = agent_dirs
    if folders is None:
        folders = _searched(Path.home() / ".claude" / "agents")
    if any((folder / f"{name}.md").is_file() for folder in folders):
        return {"kind": "agent", "name": name, "reason": None}
    return {"kind": "none", "name": None, "reason": "agent_file_missing"}
