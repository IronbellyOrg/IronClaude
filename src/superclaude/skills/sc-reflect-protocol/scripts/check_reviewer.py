#!/usr/bin/env python3
"""Refuse a project ``reflect-reviewer`` definition that is not read-only.

Agents resolve by name and a project copy under ``.claude/agents`` wins, so a
reviewed checkout can replace the shipped reviewer. Exit 0: every project
definition of that name keeps the shipped limits (or none exists). Exit 1: do not
start the reviewer. Anything this cannot read plainly is refused.

shortcut: checks the frontmatter limits, not the instructions below it; pin the
body by digest when a development checkout no longer needs to differ.
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

NAME = "reflect-reviewer"
TOOLS = frozenset(
    {
        "Read",
        "Grep",
        "Glob",
        "mcp__litellm__augment_code-augment_code_search",
        "mcp__auggie__codebase-retrieval",  # or mcp__litellm__augment_code-augment_code_search
        "mcp__codegraph__codegraph_search",
        "mcp__codegraph__codegraph_node",
        "mcp__codegraph__codegraph_callers",
        "mcp__codegraph__codegraph_impact",
    }
)
# No key outside this set: hooks, mcpServers and skills each add capability.
KEYS = frozenset(
    {"name", "description", "category", "tools", "model", "maxTurns", "permissionMode"}
)
_BLOCK = re.compile(r"^---\s*\n([\s\S]*?)---\s*\n?")
# A value that opens a quote, block or flow can swallow the lines after it.
_OPENERS = tuple("\"'|>[{&*!")
# A checkout can link an endless file or a whole disk into its agents folder.
MAX_BYTES = 256 * 1024
MAX_ENTRIES = 1000
# The line patterns slow down with the square of the line length.
MAX_LINE = 4000
_NAME_KEY = re.compile(r"""^\s*["']?name["']?\s*:""")
_PLAIN_NAME = re.compile(r"""^name:\s*(["']?)([A-Za-z0-9_:. -]+)\1\s*$""")
_LINE = re.compile(r"^([A-Za-z]+):\s*(\S.*?)\s*$")


def _frontmatter(text: str) -> list[str] | None:
    # Claude Code ends the block at the first "---", even in the middle of a line.
    match = _BLOCK.match(text.lstrip("\ufeff"))
    if not match:
        return None
    return [line.removesuffix("\r") for line in match.group(1).split("\n")]


def _is_plain(line: str) -> bool:
    if not line.replace("\t", " ").isprintable():
        return False
    match = _LINE.match(line)
    return not line.strip() or bool(match and not match.group(2).startswith(_OPENERS))


def problem(text: str) -> str | None:
    """Why this agent file must not stand in for the reviewer, or None."""
    # Claude Code counts this mark as white space and Python does not.
    if "\ufeff" in text.removeprefix("\ufeff"):
        return "a byte-order mark inside the file"
    front = _frontmatter(text)
    if front is None:
        return None
    if any(len(line) > MAX_LINE for line in front):
        return "a settings line is too long"
    names = [line for line in front if _NAME_KEY.match(line)]
    plain = _PLAIN_NAME.match(names[0]) if len(names) == 1 else None
    if plain is None:
        joined = "\n".join(front)
        if len(names) > 1 or NAME in joined or "\\" in joined:
            return "its name cannot be read plainly"
        return None
    if plain.group(2).strip() != NAME:
        # A quoted block can fake this name line and hide the real one.
        joined = "\n".join(front)
        if (NAME in joined or "\\" in joined) and not all(map(_is_plain, front)):
            return "its name cannot be read plainly"
        return None
    fields: dict[str, str] = {}
    for line in front:
        if not line.strip():
            continue
        match = _LINE.match(line)
        if not line.replace("\t", " ").isprintable():
            return "frontmatter holds a hidden line break or control character"
        if match and match.group(2).startswith(_OPENERS):
            return f"value not written plainly: {line.strip()[:60]!r}"
        if not match or match.group(1) not in KEYS or match.group(1) in fields:
            return f"frontmatter line not allowed: {line.strip()[:60]!r}"
        fields[match.group(1)] = match.group(2)
    if "tools" not in fields:
        return "no tools line, so it would get every tool"
    extra = {tool.strip() for tool in fields["tools"].split(",")} - TOOLS
    if extra:
        return f"tools outside the read-only set: {sorted(extra)}"
    if fields.get("permissionMode", "plan") != "plan":
        return "permissionMode is not plan"
    return None


def _file_problem(path: Path) -> str | None:
    try:
        if not path.is_file():  # a device or pipe would never end
            return "not a regular file"
        with path.open("rb") as handle:
            data = handle.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            return "too large to be an agent definition"
        return problem(data.decode("utf-8"))
    except (OSError, UnicodeDecodeError):
        return "it cannot be read"


def check(start: Path, home: Path, added: tuple[Path, ...] = ()) -> list[str]:
    """One line per refused definition under each start folder and every folder above."""
    refused: list[str] = []
    seen: set[str] = set()
    entries = 0
    folders = [f for s in (start, *added) for f in (s, *s.parents)]
    for folder in folders:
        if folder == home:  # the user's own installed agents
            continue
        for root, dirs, files in os.walk(folder / ".claude/agents", followlinks=True):
            real = os.path.realpath(root)
            if real in seen:
                dirs[:] = []
                continue
            seen.add(real)
            entries += 1 + len(files)
            if entries > MAX_ENTRIES:
                return [*refused, f"{root}: more than {MAX_ENTRIES} entries to check"]
            for name in files:
                if not name.endswith(".md"):
                    continue
                path = Path(root) / name
                why = _file_problem(path)
                if why:
                    refused.append(f"{path}: {why}")
    return refused


def main() -> int:
    added = tuple(Path(arg).resolve() for arg in sys.argv[1:])
    refused = check(Path.cwd().resolve(), Path.home().resolve(), added)
    for line in refused:
        print(f"E-REVIEWER-SHADOW {line}")
    return 1 if refused else 0


if __name__ == "__main__":
    sys.exit(main())
