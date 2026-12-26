"""The seeded draw: which candidate fills which case slot (SPEC.md FR-01, FR-09, FR-32, decision 4).

Pure: candidate records, a seed and rejection records in, draw records out. Every order comes from
sha256, so the result depends on neither the Python version nor hash randomisation.
"""

import hashlib
from collections import Counter

from . import formats

FORMAT = "ftd-draw/1"
PILOTS = ("p1", "p2", "p3")
BATCHES = tuple(tuple(f"c{number:02d}" for number in range(first, first + 10)) for first in (1, 11, 21))
SLOTS = PILOTS + BATCHES[0] + BATCHES[1] + BATCHES[2]  # the filling order
SECOND = "second case of its package: no candidate of an unused package was left"


class DrawError(Exception):
    """The draw cannot be made: a key given or rejected twice, an unknown key rejected, too few candidates."""


def _rank(seed, word, *parts):
    return hashlib.sha256("\n".join((str(seed), word, *parts)).encode("utf-8")).hexdigest()


def _key(record):
    return record["package"], record["task"]


def roles(seed):
    """Per slot name: use, kind, batch and safety. The seed decides which names are planted."""

    def mixed(names):
        return sorted(names, key=lambda name: _rank(seed, "slot", name))

    clean, planted, spare = mixed(PILOTS)
    found = {clean: ("pilot", "clean", None, False), planted: ("pilot", "planted", None, False)}
    found[spare] = ("spare-pilot", "planted", None, False)
    for batch, names in enumerate(BATCHES, 1):
        for place, name in enumerate(mixed(names)):  # the first five are planted, the first 2 (batch 3: 1) safety
            found[name] = ("scored", "planted" if place < 5 else "clean", batch, place < (2 if batch < 3 else 1))
    return found


def assign(candidates, seed, rejections=()):
    """The draw records: the 33 slots in filling order, the spares in seeded order, the rejected candidates."""
    by_key = {_key(candidate): candidate for candidate in candidates}
    if len(by_key) != len(candidates):
        raise DrawError("a candidate (package and task) is given twice")
    order = sorted(by_key, key=lambda key: (_rank(seed, "candidate", *key), key))
    held, rejected, early, replaced = {}, {}, set(), {name: [] for name in SLOTS}

    def fill(name):
        """The next spare: of a package with no slot; when there is none, of a package with exactly one."""
        slots = Counter(key[0] for key in held.values())
        free = [key for key in order if key not in held.values() and (key not in rejected or key in early)]
        chosen = next((key for limit in (0, 1) for key in free if slots[key[0]] == limit), None)
        if chosen is None:
            raise DrawError(f"too few candidates: no spare is left for slot {name}")
        if chosen in early:  # the file is append-only (TRIMMING.md rule 5): this order would lose a reason
            raise DrawError(f"the rejection of {chosen[0]} {chosen[1]} stands before the line whose slot it would fill")
        held[name] = chosen

    for name in SLOTS:
        fill(name)
    for rejection in rejections:  # applied after the filling, so a line added at the end moves no untouched slot
        key = _key(rejection)
        if key not in by_key or key in rejected:
            problem = "is rejected twice" if key in rejected else "is not in the candidate list"
            raise DrawError(f"the rejected candidate {key[0]} {key[1]} {problem}")
        rejected[key] = rejection["reason"]
        early.update({key} - set(held.values()))  # rejected while it held no slot
        for name in [name for name in SLOTS if held[name] == key]:
            del held[name]  # emptied first: it no longer counts as a slot of that package
            replaced[name].append(f"replaces {key[0]} {key[1]}: {rejection['reason']}")
            fill(name)

    def record(key, use, kind=None, batch=None, safety=False, name=None, note=None):
        fields = {field: by_key[key][field] for field in formats._CANDIDATE_FIELDS}  # no other key of the record
        draw = {"format": FORMAT, "seed": seed, "id": name, "use": use, "kind": kind, "batch": batch, "safety": safety}
        return {**fields, **draw, "note": note}  # the drawn fields last: nothing writes over them

    # notes are worked out last, from the final slots only
    slots, role = Counter(key[0] for key in held.values()), roles(seed)
    records = []
    for name in SLOTS:
        parts = replaced[name] + ([SECOND] if slots[held[name][0]] == 2 else [])
        records.append(record(held[name], *role[name], name=name, note="; ".join(parts) or None))
    records += [record(key, "spare") for key in order if key not in held.values() and key not in rejected]
    return records + [record(key, "rejected", note=reason) for key, reason in rejected.items()]
