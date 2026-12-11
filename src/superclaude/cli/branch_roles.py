"""Read the branch roles file, .github/branch-roles.conf (git-config style).

Reads at call time only: no cache, no option, no environment variable.
"""

import configparser
import re
from pathlib import Path

ROLES_FILE = ".github/branch-roles.conf"
# Same pattern as L2_RE_BR in hooks/scripts/launch-level-pre-push.sh.
BRANCH_NAME = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9._/-]{0,254}$")
# What git check-ref-format also rejects and a character class cannot express.
_GIT_REJECTS = re.compile(r"\.\.|//|[./]$|/\.|\.lock(?:/|$)")


def _git_value(raw: str) -> str:
    """Drop the quotes and the trailing # or ; comment, the way git config does."""
    out, quoted = [], False
    for ch in raw:
        if ch == '"':
            quoted = not quoted
        elif quoted and ch.isspace():
            return raw  # git keeps this space; the name pattern then rejects the quote
        elif ch in "#;" and not quoted:
            break
        else:
            out.append(ch)
    return raw if quoted else "".join(out).rstrip()


def roles(root, *required: str) -> dict[str, str]:
    """Return the keys under [roles] of <root>/.github/branch-roles.conf."""
    # default_section="" cannot be a header, so [DEFAULT] is an ordinary section, as in git.
    parser = configparser.ConfigParser(
        interpolation=None, strict=True, default_section=""
    )
    try:
        with open(Path(root) / ROLES_FILE, encoding="utf-8") as fh:
            parser.read_file(fh)
    except OSError as exc:
        raise ValueError(
            f"{ROLES_FILE} cannot be read ({exc}); create it with a [roles] section"
        ) from exc
    except configparser.Error as exc:
        raise ValueError(f"{ROLES_FILE} is not valid: {exc}") from exc
    if not parser.has_section("roles"):
        raise ValueError(f"{ROLES_FILE} has no [roles] section; add one")
    found = {key: _git_value(value) for key, value in parser.items("roles")}
    for key, value in found.items():
        if not BRANCH_NAME.fullmatch(value) or _GIT_REJECTS.search(value):
            raise ValueError(f"{ROLES_FILE}: roles.{key} is not a plain branch name")
    for key in required:
        if key not in found:
            raise ValueError(
                f"{ROLES_FILE}: roles.{key} is missing; add the key under [roles]"
            )
    return found
