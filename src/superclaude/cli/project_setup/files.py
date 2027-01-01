"""Write the starter files into the working tree. Never overwrites, follows no link, runs no git.

GitHub is only read (does the owner supply default issue forms?).
"""

from __future__ import annotations

import tempfile
from collections.abc import Callable
from importlib import resources
from pathlib import Path

from superclaude.cli.branch_roles import BRANCH_NAME, ROLES_FILE
from superclaude.cli.branch_roles import roles as read_roles
from superclaude.cli.issue_watch.runner import Runner

from . import github

FORMS = ("bug_report.yml", "feature_request.yml", "config.yml")
_FORM_DIR = Path(".github/ISSUE_TEMPLATE")
_OTHERS = (
    ("PULL_REQUEST_TEMPLATE.md", Path(".github/PULL_REQUEST_TEMPLATE.md")),
    ("pull-request-check.yml", Path(".github/workflows/pull-request-check.yml")),
)


def template(name: str) -> str:
    return resources.files(__package__).joinpath("templates", name).read_text("utf-8")


def roles_text(development: str, staging: str | None, release: str | None) -> str:
    """The branch roles file; ``ValueError`` for a name git or the reader would refuse."""
    lines = ["[roles]"]
    for key, value in (
        ("development", development),
        ("staging", staging),
        ("release", release),
    ):
        if value is None:
            continue
        if not BRANCH_NAME.fullmatch(value):
            raise ValueError(f"--{key}: not a plain branch name")
        lines.append(f"\t{key} = {value}")
    text = "\n".join(lines) + "\n"
    with tempfile.TemporaryDirectory() as tmp:  # the reader has the last word
        (Path(tmp) / ".github").mkdir()
        (Path(tmp) / ROLES_FILE).write_text(text, "utf-8")
        read_roles(tmp, "development")
    return text


def _linked(checkout: Path, relative: Path) -> bool:
    """True when the target or any folder above it inside the checkout is a symbolic link."""
    path = checkout
    for part in relative.parts:
        path = path / part
        if path.is_symlink():
            return True
    return False


def _create(
    checkout: Path, relative: Path, text: str, say: Callable[[str], None]
) -> None:
    if _linked(checkout, relative):
        say(f"not written (symbolic link): {relative}")
        return
    target = checkout / relative
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        say(f"not written ({exc.strerror}): {relative}")
        return
    try:
        with open(target, "x", encoding="utf-8") as handle:
            handle.write(text)
    except FileExistsError:
        say(f"kept (already there): {relative}")
    except OSError as exc:
        say(f"not written ({exc.strerror}): {relative}")
    else:
        say(f"written: {relative}")


def _forms_reason(checkout: Path, runner: Runner, owner: str) -> str:
    """Why no issue form may be written, or ``""``."""
    if _linked(checkout, _FORM_DIR):
        return "the folder is behind a symbolic link"
    folder = checkout / _FORM_DIR
    if folder.exists() and (not folder.is_dir() or any(folder.iterdir())):
        return "the folder already holds files"
    try:
        found = github.contents(runner, f"{owner}/.github", ".github/ISSUE_TEMPLATE")
    except github.Unreadable:
        return "the owner's default forms could not be read"
    return "the owner supplies default forms" if found else ""


def write_files(
    checkout: Path,
    owner: str,
    roles: str,
    runner: Runner,
    say: Callable[[str], None],
) -> None:
    reason = _forms_reason(checkout, runner, owner)
    if reason:
        say(f"no issue forms written: {reason}")
    else:
        for name in FORMS:
            _create(checkout, _FORM_DIR / name, template(name), say)
    for name, relative in _OTHERS:
        _create(checkout, relative, template(name), say)
    _create(checkout, Path(".github/branch-roles.conf"), roles, say)
    say("Nothing was staged or committed. Review the files and open a pull request.")
