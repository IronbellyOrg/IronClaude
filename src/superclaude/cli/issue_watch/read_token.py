"""The optional read-only GitHub token of the issue watcher (issue 815).

When a token is supplied, every ``gh`` read runs with it as ``GH_TOKEN``; the two
writes (the notice comment and the trigger label) keep the ``gh`` login, and so does
the one read ``check-config`` makes to compare the two accounts. The token
comes from the environment variable ``ENV_VAR`` or from a file, because cron gives
the watcher no more than ``PATH`` and ``HOME``. The value is never put in an argv,
a message or a log, and the variable never reaches a child other than the
watcher's own ``once`` child.
"""

from __future__ import annotations

import os
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

from .generate import DEFAULT_CONFIG_DIR

ENV_VAR = "SUPERCLAUDE_ISSUE_WATCH_READ_TOKEN"
TOKEN_FILE_NAME = "issue-watch-read-token"


class TokenError(Exception):
    """A token was supplied but cannot be used; the message names the source only."""


@dataclass(frozen=True)
class ReadToken:
    value: str = field(repr=False)
    source: str  # "environment" or "file"


def _checked(raw: str, source: str, where: str) -> ReadToken:
    value = raw.strip()
    if not value or not value.isprintable() or any(c.isspace() for c in value):
        raise TokenError(f"the read token in {where} is empty or malformed")
    return ReadToken(value, source)


def load() -> ReadToken | None:
    """The supplied token, or None when there is none. Never falls back silently."""
    raw = os.environ.get(ENV_VAR)
    if raw:
        return _checked(raw, "environment", ENV_VAR)
    try:
        path = Path(DEFAULT_CONFIG_DIR).expanduser() / TOKEN_FILE_NAME
    except RuntimeError:  # no home directory, so there is no token file
        return None
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        if path.is_symlink():
            raise TokenError(f"the read token file {path} cannot be read") from None
        return None
    except (OSError, UnicodeDecodeError):
        raise TokenError(f"the read token file {path} cannot be read") from None
    return _checked(text, "file", str(path))


def _is_write(argv: list[str]) -> bool:
    """True for the two writes of this package: a label creation, or a non-GET ``api``."""
    verb = argv[1:3]
    if len(verb) == 2 and verb[0] == "label" and verb[1] == "create":
        return True
    if verb[:1] == ["api"] and "--method" in argv:
        return argv[argv.index("--method") + 1] != "GET"
    return False


def env_for(token: ReadToken | None) -> Callable[[list[str]], dict[str, str] | None]:
    """The child environment per argv; None means "inherit the process environment"."""

    def child_env(argv: list[str]) -> dict[str, str] | None:
        env = dict(os.environ)
        if argv[1:3] != ["issue-watch", "once"]:  # that child loads the token itself
            env.pop(ENV_VAR, None)
        if token is not None and argv[0] == "gh" and not _is_write(argv):
            env["GH_TOKEN"] = token.value
        return None if env == os.environ else env

    return child_env
