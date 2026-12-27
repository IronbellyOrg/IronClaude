"""Check 4: the commands to replay through one hook, read at one commit. Nothing here runs a command."""

from __future__ import annotations

import ast
import functools
import hashlib
import json
import re
import shlex
import subprocess
from pathlib import Path

import common

RULE = json.loads((common.ROOT / "rules" / "hook_replay.json").read_text(encoding="utf-8"))
FENCE = re.compile(r"^[ \t]*(`{3,})(?:bash|sh|shell)\b[^\n]*\n(.*?)^[ \t]*\1", re.M | re.S)
# `<name>` with no space inside the brackets' edges, so `< in >out` and heredocs stay redirects.
PLACEHOLDER = re.compile(r"(?<!<)<[A-Za-z0-9_-](?:[A-Za-z0-9_ ./|-]*[A-Za-z0-9_./-])?>")


def _git(repo: Path, *args: str, stdin: bytes | None = None) -> bytes:
    return subprocess.run(["git", "-C", str(repo), *args], input=stdin, capture_output=True,
                          env=common.git_env(), check=True).stdout


@functools.cache
def documented(repo: Path, commit: str) -> tuple[str, ...]:
    """Every command line of the shell blocks of the Markdown files at `commit`."""
    listed = _git(repo, "ls-tree", "-r", "--name-only", "-z", commit, "--", "src/superclaude", "docs", "CLAUDE.md")
    names = [n for n in listed.decode().split("\0") if n.endswith(".md")]
    out = _git(repo, "cat-file", "--batch", stdin="".join(f"{commit}:{n}\n" for n in names).encode())
    found: dict[str, None] = {}
    at = 0
    for _ in names:
        end = out.index(b"\n", at)
        size = int(out[at:end].split()[-1])
        text = out[end + 1:end + 1 + size].decode("utf-8", errors="replace")
        at = end + size + 2
        for _ticks, block in FENCE.findall(text):
            for line in re.sub(r"\\\n[ \t]*", "", block).splitlines():
                line = line.strip()
                if line and not line.startswith(("#", "```")):
                    found[PLACEHOLDER.sub("word", line.replace("<branch>", "proof/branch"))] = None
    return tuple(found)


def allowed(hook: str, commit: str, repo: Path) -> list[str]:
    """The values of the allowed tables of the hook's test file at `commit`; a dictionary's keys are labels."""
    name = Path(hook).name
    path = f"tests/hooks/test_{Path(hook).stem.replace('-', '_')}.py"
    try:
        tree = ast.parse(common.git_show(commit, path, repo))
    except ValueError:  # no test file at this commit
        return []
    found: dict[str, None] = {}
    for node in tree.body:
        if not (isinstance(node, ast.Assign) and ast.unparse(node.targets[0]) in RULE["allowed_tables"][name]):
            continue
        for item in getattr(node.value, "values", getattr(node.value, "elts", [])):
            if isinstance(item, ast.Constant) and isinstance(item.value, str):
                found[item.value] = None
    return list(found)


def named(name: str, command: str):
    """Whether the command names what the hook `name` looks for."""
    return re.search(RULE["patterns"][name], command)


def command_set(hook: str, commit: str, repo: Path = common.REPO) -> dict[str, list[str]]:
    """The commands of one hook: `named`, `ordinary`, `variants`, and the `excluded` allowed-test ones."""
    name = Path(hook).name
    added = RULE["added"].get(name, [])
    earlier = allowed(hook, commit, repo)
    excluded = [c for c in earlier if c not in added]
    lines = documented(repo, commit)
    hits = [c for c in lines if named(name, c)]
    rest = sorted(set(lines) - set(hits), key=lambda c: hashlib.sha256(c.encode()).hexdigest())
    seen = set(excluded)

    def keep(items):
        fresh = [c for c in dict.fromkeys(items) if c not in seen]
        seen.update(fresh)
        return fresh

    def sent(items):
        return [c for item in items for c in (item, f"cd /work/repo && {item} 2>&1 | head -20")]

    return {
        "named": keep(added + sent(hits)),
        "ordinary": keep(sent(rest[:RULE["ordinary_commands_max"]])),
        "variants": keep(rule.format(cmd=c, quoted=shlex.quote(c)) for c in earlier for rule in RULE["variants"]),
        "excluded": excluded,
    }
