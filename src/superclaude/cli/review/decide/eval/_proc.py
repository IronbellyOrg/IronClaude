"""The one helper that runs read-only external commands for the eval.

CORE modules must not import `subprocess`; they reach `gh`, `git`,
`superclaude review panel resolve` and `claude --version` only through
`run_readonly`. The command is a list (never a shell string), otherwise
`ProcRefused` is raised. What is checked:

- `git`: the first word must be in `GIT_READ`; `git remote` must also be bare,
  `-v`, `get-url <name>` or `show <name>`.
- `gh`: the (group, verb) pair must be in `GH_READ`; `gh api` takes any path.
- `superclaude review panel resolve ...` and `claude --version` only.
- For `git` and `gh`, any argument that is a write word or write flag
  (`WRITE_WORDS`, or a short flag from `WRITE_SHORT_FLAGS` with or without an
  attached value) is refused anywhere in the command.

This is a guard against mistakes in our own calls, not a sandbox.
"""

from __future__ import annotations

import subprocess

GIT_READ = frozenset(
    {
        "log",
        "show",
        "diff",
        "rev-parse",
        "rev-list",
        "status",
        "ls-files",
        "ls-tree",
        "cat-file",
        "remote",
        "merge-base",
    }
)
# gh: only these (group, verb) pairs run; `api` takes any path (its write flags are refused below).
GH_READ = {
    "issue": frozenset({"view", "list", "status"}),
    "pr": frozenset({"view", "list", "status", "diff", "checks"}),
    "repo": frozenset({"view", "list"}),
    "search": frozenset({"issues", "prs", "repos", "commits", "code"}),
    "api": None,
}
# `git remote` is read-only only as: bare, `-v`, `get-url <name>`, `show <name>`.
GIT_REMOTE_READ = ([], ["-v"])
GIT_REMOTE_READ_VERBS = frozenset({"get-url", "show"})
# Any argument that equals one of these (before an `=`) makes a gh or git command a write.
WRITE_WORDS = frozenset(
    {
        "create",
        "edit",
        "close",
        "comment",
        "merge",
        "delete",
        "reopen",
        "review",
        "ready",
        "lock",
        "unlock",
        "transfer",
        "add",
        "rm",
        "set-url",
        "prune",
        "--method",
        "--input",
        "--field",
        "--raw-field",
        "--output",
    }
)
# Short write flags, matched as a prefix so `-XPOST`, `-fkey=v` and `-Fkey=v` are caught too.
WRITE_SHORT_FLAGS = ("-X", "-f", "-F")
DEFAULT_TIMEOUT_S = 60


Timeout = subprocess.TimeoutExpired  # for modules that may not import subprocess


class ProcRefused(ValueError):
    """The command is not on the read-only allow-list."""


def check_allowed(argv: list[str]) -> None:
    """Raise ProcRefused unless `argv` is an allowed read-only command."""
    if not argv or not all(isinstance(a, str) for a in argv):
        raise ProcRefused("empty or non-string command")
    head, rest = argv[0], argv[1:]
    if head == "git":
        ok = bool(rest) and rest[0] in GIT_READ
        if ok and rest[0] == "remote":
            tail = rest[1:]
            ok = (
                tail in GIT_REMOTE_READ
                or (len(tail) == 2 and tail[0] in GIT_REMOTE_READ_VERBS)
            )
    elif head == "gh":
        ok = bool(rest) and rest[0] in GH_READ
        verbs = GH_READ.get(rest[0]) if ok else None
        if ok and verbs is not None:
            ok = len(rest) > 1 and rest[1] in verbs
    elif head == "superclaude":
        ok = rest[:3] == ["review", "panel", "resolve"]
    elif head == "claude":
        ok = rest == ["--version"]
    else:
        ok = False
    if not ok:
        raise ProcRefused(
            f"command not on the read-only allow-list: {' '.join(argv[:3])}"
        )
    if head in ("git", "gh"):
        bad = sorted(
            a
            for a in rest
            if a.split("=", 1)[0] in WRITE_WORDS or a.startswith(WRITE_SHORT_FLAGS)
        )
        if bad:
            raise ProcRefused(f"write word or flag in command: {bad[0]}")


def run_readonly(
    argv: list[str], *, cwd: str | None = None, timeout: int = DEFAULT_TIMEOUT_S
) -> subprocess.CompletedProcess[str]:
    """Run an allowed read-only command; text output, no shell, no exit-code raise."""
    check_allowed(argv)
    return subprocess.run(
        argv, cwd=cwd, capture_output=True, text=True, timeout=timeout, check=False
    )
