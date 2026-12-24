"""The argv check of the sweep engine (issue 1210, Stage 1).

A ``Policy`` is data: the templates a caller may run, the placeholders its templates use, and the
tokens that are refused in any position. ``check`` matches an argv against the templates exactly,
by the rules of ``probes.check_orca_argv``: same length, each token equal to its template token or,
for a placeholder, fully matching the placeholder's pattern. The sweep keeps its own objects and
matchers (``probes.ALLOWED_ORCA``, ``check_orca_argv``); the ask module builds its policies from this.

A rejection is ``ArgvRejected``, an ``OSError`` and never a ``ValueError``: callers on the ask path
catch ``OSError`` and fail open, and a ``ValueError`` there would escape as exit 1 (fail closed).
Nothing here starts a process; a rejected argv has not been run.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field

from .orca import RUN_CURSOR_RE, RUN_PAGE_LIMIT

FORBIDDEN_TOKENS = frozenset(
    {"--include-remote"}
)  # rejected in any position, as in probes


PR_LIST_LIMIT = 300  # the one place the open-pull-request read's row limit is written


class ArgvRejected(OSError):
    """An argv matched no template of the policy."""


@dataclass(frozen=True)
class Policy:
    """The argv one caller may run. ``placeholders`` maps a template token to a regex pattern."""

    templates: tuple[tuple[str, ...], ...]
    placeholders: Mapping[str, str] = field(default_factory=dict)
    forbidden: frozenset[str] = FORBIDDEN_TOKENS


def _matches(policy: Policy, template: str, token: str) -> bool:
    pattern = policy.placeholders.get(template)
    if pattern is None:
        return template == token
    return (
        re.fullmatch(pattern, token, re.DOTALL) is not None
    )  # free text may hold newlines


def check(policy: Policy, argv: Iterable[str]) -> None:
    """Raise ``ArgvRejected`` unless ``argv`` matches one template of ``policy`` exactly."""
    args = tuple(argv)
    ok = all(isinstance(a, str) for a in args) and not policy.forbidden.intersection(
        args
    )
    if ok:
        for template in policy.templates:
            if len(template) == len(args) and all(
                _matches(policy, t, a) for t, a in zip(template, args)
            ):
                return
    shown = args[:4] if all(isinstance(a, str) for a in args) else ()
    raise ArgvRejected(f"argv is not allowed: {shown!r} ({len(args)} tokens)")


# The ``gh`` family: one read, the open pull requests of one repository. The repository is a plain
# ``<owner>/<name>`` (no host, no URL, no leading dash); the limit is ``PR_LIST_LIMIT``, never a
# literal. ``gh pr list`` has no page flag, so the source reads once.
GH_PR_LIST = Policy(
    (
        (
            *("gh", "pr", "list", "--repo", "<repo>", "--state", "open"),
            *("--json", "number,title,headRefName,isDraft"),
            *("--limit", str(PR_LIST_LIMIT)),
        ),
    ),
    {"<repo>": r"[A-Za-z0-9_.][A-Za-z0-9_.-]*/[A-Za-z0-9_.-]+"},
)


def check_gh(argv: Iterable[str]) -> None:
    """Raise ``ArgvRejected`` unless ``argv`` is the one allowed ``gh pr list`` read."""
    check(GH_PR_LIST, argv)


# The coordinator inbox read (issue 1347, stage 2, Task 12): one Orca read, the listing of one Run's
# coordinator mailbox (``--terminal run:<run>``). A listing marks nothing read ("peek") and needs no
# calling terminal, which ``check`` does, so ``check`` has no template in any form; ``--ack`` is refused
# in any position. The Run id equals ``sweep.probes.RUN_ID_RE`` (a test pins the two).
RUN_ID = r"run_[0-9a-f]{12}"
INBOX_ROW_LIMIT = 200  # the one place the inbox listing's row limit is written
ORCA_INBOX_PEEK = Policy(
    (
        (
            *("orchestration", "inbox", "--terminal", "<mailbox>"),
            *("--limit", str(INBOX_ROW_LIMIT), "--json"),
        ),
    ),
    {"<mailbox>": "run:" + RUN_ID},
    FORBIDDEN_TOKENS | {"--ack"},
)


def check_inbox_peek(argv: Iterable[str]) -> None:
    """Raise ``ArgvRejected`` unless ``argv`` is the one allowed non-consuming inbox read."""
    check(ORCA_INBOX_PEEK, argv)


# The Run list (issue 1735): the first page and a later page, the two forms ``orca.read_run_list``
# sends. A policy that allows this read takes these templates and their placeholder.
_RUN_LIST = ("orchestration", "run-list", "--json", "--limit", str(RUN_PAGE_LIMIT))
RUN_LIST = Policy(
    (_RUN_LIST, (*_RUN_LIST, "--cursor", "<cursor>")),
    {"<cursor>": RUN_CURSOR_RE},
)
