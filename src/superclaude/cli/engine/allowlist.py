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

FORBIDDEN_TOKENS = frozenset(
    {"--include-remote"}
)  # rejected in any position, as in probes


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
