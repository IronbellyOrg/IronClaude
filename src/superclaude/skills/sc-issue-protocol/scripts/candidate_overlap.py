#!/usr/bin/env python3
"""Screen the issues found by the /sc:issue --create lookup against a new description.

Standard library only. Create Wave 1 runs this script on the candidates it
fetched, so the choice of which candidates the Wave 1b judge reads is tested
code, not prose. It never assigns a kind (Duplicate, Overlap and so on): it only
says which candidates share enough distinctive words with the description to be
worth reading.

Usage:
    candidate_overlap.py --new <description file> --candidates <candidates json> [--limit N]

The candidates file is a JSON list of objects with ``number``, ``title``,
``state``, ``url``, ``id``, ``found_by`` and ``body``. One JSON list is printed,
best first, holding for every candidate ``number``, ``state`` (OPEN, CLOSED or
UNKNOWN), ``id``, ``found_by``, ``score``, ``shared_terms`` (sorted; words of the
description only) and ``shortlisted``. It never prints a title or a body, so a
model that holds a shell can run it without reading other people's text.
``shortlisted`` is true when the candidate's title plus body share at least three
distinct terms with the description and at least half of the description's
distinctive terms, so long bodies that share only common words are not read; a
description with fewer than three distinctive terms needs all of them, so a short
request can still reach the judge. The heading line of templates/description.md is
dropped from the description before its terms are taken. ``--limit`` cuts the list.

Exit 2 with a one-line message on a missing or unreadable file or invalid JSON.

shortcut: shared distinctive terms, not semantic similarity; upgrade when a real
duplicate pair is missed by it.
"""

import argparse
import json
import math
import re
import sys

MIN_SHARED = 3
MIN_WORD = 4
# A shortlisted candidate covers at least this share of the description's terms.
COVERAGE = 0.5

_COMMON = (
    "about above after again also another because been before being between both "
    "cannot could does done each either else even every from have having here "
    "into itself just like made make many more most much must never only other "
    "otherwise over same shall should since some such than that their them then "
    "there these they this those through under until upon used using very want "
    "were what when where whether which while will with within without would your"
)
# Heading words of the issue templates, so template text alone never shortlists.
_TEMPLATE = (
    "feature summary problem statement story proposed solution acceptance "
    "criteria priority approach plan test issue related issues affected "
    "components template fill placeholder heading known yet never invent fact "
    "write"
)
STOP = frozenset((_COMMON + " " + _TEMPLATE).split())

_WORD = re.compile(r"[a-z0-9][a-z0-9_-]*")
# Wave 0 writes the description into templates/description.md, which starts with this
# heading line; its words (description, given, create) are not part of the request.
# Only that first line goes: the same line elsewhere in a request stays in it.
_TEMPLATE_HEADING = re.compile(
    r"\A\s*#[ \t]+Description given to /sc:issue --create[ \t]*(?:\r?\n|\Z)"
)


def terms(text: str) -> set[str]:
    """Distinctive words of a text: lower case, 4+ characters, not a stop word."""
    return {
        w for w in _WORD.findall(text.lower()) if len(w) >= MIN_WORD and w not in STOP
    }


def ranked_terms(text: str) -> list[str]:
    """The distinctive words of a text, most frequent first, then longest, then A to Z."""
    wanted = terms(text)
    counts: dict[str, int] = {}
    for word in _WORD.findall(text.lower()):
        if word in wanted:
            counts[word] = counts.get(word, 0) + 1
    return sorted(counts, key=lambda w: (-counts[w], -len(w), w))


def _int(value: object) -> int | None:
    """An integer field of a candidate, or None for anything else."""
    return value if isinstance(value, int) and not isinstance(value, bool) else None


def _state(value: object) -> str:
    """OPEN or CLOSED, else UNKNOWN: a fixed word, never text of the candidate."""
    word = value.upper() if isinstance(value, str) else ""
    return word if word in ("OPEN", "CLOSED") else "UNKNOWN"


def without_heading(description: str) -> str:
    """The description without the first line when it is the template's heading."""
    return _TEMPLATE_HEADING.sub("", description, count=1)


def screen(
    description: str, candidates: list[dict], limit: int | None = None
) -> list[dict]:
    """Score every candidate against the description, best first."""
    wanted = terms(without_heading(description))
    # A short description cannot share MIN_SHARED terms, so it needs all of its own
    # terms instead; a description with none can shortlist nothing (needed is 1).
    needed = max(
        1, min(max(MIN_SHARED, math.ceil(COVERAGE * len(wanted))), len(wanted))
    )
    rows = []
    for cand in candidates:
        shared = sorted(
            wanted & terms(f"{cand.get('title', '')} {cand.get('body', '')}")
        )
        # Only numbers, a fixed state word and terms of the description are printed:
        # never a title, a body or any other text of the candidate.
        rows.append(
            {
                "number": _int(cand.get("number")),
                "state": _state(cand.get("state")),
                "id": _int(cand.get("id")),
                "found_by": _int(cand.get("found_by")),
                "score": len(shared),
                "shared_terms": shared,
                "shortlisted": len(shared) >= needed,
            }
        )
    rows.sort(
        key=lambda r: (-r["score"], r["number"] if r["number"] is not None else 0)
    )
    return rows[:limit] if limit is not None else rows


def _fail(message: str) -> None:
    print(f"candidate_overlap: {message}", file=sys.stderr)
    raise SystemExit(2)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--new", required=True, help="file holding the new description")
    parser.add_argument("--candidates", required=True, help="JSON list of candidates")
    parser.add_argument("--limit", type=int, default=None, help="keep the best N")
    args = parser.parse_args(argv)
    try:
        with open(args.new, encoding="utf-8") as handle:
            description = handle.read()
        with open(args.candidates, encoding="utf-8") as handle:
            candidates = json.load(handle)
    except UnicodeDecodeError:
        _fail("input is not valid UTF-8 text")
    except OSError as err:
        _fail(f"cannot read {err.filename or 'input'}: {err.strerror or err}")
    except json.JSONDecodeError as err:
        _fail(f"invalid JSON in {args.candidates}: {err}")
    if not isinstance(candidates, list) or not all(
        isinstance(c, dict) for c in candidates
    ):
        _fail(f"{args.candidates} must hold a JSON list of objects")
    print(json.dumps(screen(description, candidates, args.limit)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
