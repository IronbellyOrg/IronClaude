"""The two-judge support rating of the /sc:handoff eval (design section 8.5, MR section 7.3).

It is narrow: the "why" clauses of DECISION and RULED_OUT items and the meaning checks,
which a literal marker cannot score. The caller passes the items and makes the model
calls. This module reads one file, its own prompt, and never a key.
"""

from __future__ import annotations

import json
from collections.abc import Callable, Collection, Iterable, Mapping, Sequence
from pathlib import Path

PROMPT_PATH = Path(__file__).resolve().parent / "data" / "judge-prompt.md"
SUPPORTED, UNSUPPORTED, UNRESOLVED = "supported", "unsupported", "unresolved"
INVALID = "invalid"  # a judge call gave no answer that counts: not a disagreement


class JudgeError(Exception):
    """A refused path or judge pair."""


def load_prompt(path: Path | str = PROMPT_PATH) -> str:
    """The prompt text. Any path but the prompt file, a key file included, is refused."""
    if Path(path).resolve() != PROMPT_PATH:
        raise JudgeError("the judge loader opens its prompt file only, never a key")
    return PROMPT_PATH.read_text(encoding="utf-8")


def check_judges(
    judges: Sequence[str], barred: Collection[str], classes: Mapping[str, str]
) -> None:
    """Two judges of two classes, neither a model in ``barred`` (the assembler and the
    reviewers of the arm under test)."""
    found = [classes.get(judge) for judge in judges]
    if len(judges) != 2 or None in found or found[0] == found[1]:
        raise JudgeError("the rating needs two judges of two known classes")
    if set(judges) & set(barred):
        raise JudgeError("a judge is the assembler or a reviewer of the arm under test")


def build_prompt(record: str, note: str, *, swapped: bool) -> str:
    blocks = [f"RECORD:\n{record}", f"NOTE:\n{note}"]
    if swapped:
        blocks.reverse()
    return "\n\n".join([load_prompt().rstrip("\n"), *blocks]) + "\n"


def _vote(reply: str | None) -> str | None:
    """The verdict of one reply; None for any other shape."""
    try:
        value = json.loads(reply.strip())["supported"]
        return {"yes": SUPPORTED, "no": UNSUPPORTED}[value]
    except (AttributeError, ValueError, KeyError, TypeError):
        return None


def rate(
    items: Mapping[str, tuple[str, str]],
    judges: Sequence[str],
    ask: Callable[[str, str], str | None],
    *,
    barred: Collection[str],
    classes: Mapping[str, str],
) -> dict[str, str]:
    """Rate ``items`` (id to ``(record, note)``) with ``ask(model, prompt)``, which
    returns the reply text, or None when the call and its reruns gave no answer that
    counts. The second judge sees the two blocks swapped. A label needs both judges to
    agree; an item with such a call is ``invalid`` and anything else is
    ``unresolved``."""
    check_judges(judges, barred, classes)
    ratings = {}
    for item_id, (record, note) in items.items():
        replies = [
            ask(judge, build_prompt(record, note, swapped=swapped))
            for judge, swapped in zip(judges, (False, True))
        ]
        if None in replies:
            ratings[item_id] = INVALID
            continue
        first, second = map(_vote, replies)
        ratings[item_id] = first if first and first == second else UNRESOLVED
    return ratings


def tally(labels: Iterable[str]) -> dict[str, int]:
    """``unresolved`` and ``invalid`` are reported apart and count in neither
    ``supported`` nor ``rated``."""
    labels = list(labels)
    supported = labels.count(SUPPORTED)
    return {
        "supported": supported,
        "rated": supported + labels.count(UNSUPPORTED),
        "unresolved": labels.count(UNRESOLVED),
        "invalid": labels.count(INVALID),
    }
