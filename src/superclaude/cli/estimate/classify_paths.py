"""The one path classifier: changed paths to registry entries, plus the structural complexity word.

The registry is ``.dev/estimation/subsystems.json`` (a draft proposal for Clay). Rules, in order:

1. A path under an ``ignore`` prefix is ignored (counts 0 and is its own accounting bucket).
2. Any other path is matched to the entry (or ``restates`` link) with the longest matching prefix, by string prefix.
3. A path no prefix matches is listed as ``unmapped:<top folder>`` (``unmapped:.`` for a file at the repository root).
4. Distinct entries are counted. A ``restates`` path is mapped; it adds its link's entry only when the change touches
   none of the link's listed sources (it counts 1), and nothing when it touches one (it counts 0).

Per pull request three accounting outputs (mapped, ignored, unmapped paths) are returned, and their total must equal the
acquired paths of that pull request. A pull request flagged ``files_truncated`` is counted separately and never counts as
passing that check (X-001).

The structural word is ``complex`` when two or more entries are touched or an issue label of ``FLAG_LABELS`` is set,
else ``not-complex``. The issue labels ``security`` and ``data-migration`` are the source of the flag; whether the
repository really uses those label names is UNVERIFIED (see ``registry-per-claim.md``). No cutoff, band or floor
is chosen here beyond the two-entry rule of the issue protocol's complexity table.

Standard library only; no other tool module is imported.
"""

from __future__ import annotations

import json
from pathlib import Path

FLAG_LABELS = ("security", "data-migration")
COMPLEX = "complex"
NOT_COMPLEX = "not-complex"
MIN_ENTRIES_FOR_COMPLEX = 2
MAPPED, IGNORED, UNMAPPED = "mapped", "ignored", "unmapped"
PASS, FAIL, TRUNCATED = "pass", "fail", "truncated"
REQUIRED_IGNORE = (".dev/", ".claude/")
ENTRY_FIELDS = ("name", "capability", "boundary")


class RegistryError(Exception):
    """The registry file does not meet the rules of the draft."""


class AccountingError(Exception):
    """mapped plus ignored plus unmapped paths differ from the acquired paths of a pull request."""


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _text_list(value):
    return isinstance(value, list) and bool(value) and all(_text(v) for v in value)


class Registry:
    """A validated registry. ``rules`` is the list of ``(prefix, entry name, restates link or None)``."""

    def __init__(self, data):
        self.data = validate(data)
        self.ignore = tuple(data["ignore"])
        self.rules = [
            (p, e["name"], None) for e in data["entries"] for p in e["prefixes"]
        ]
        self.rules += [(r["prefix"], r["entry"], r) for r in data.get("restates", [])]
        self.names = [e["name"] for e in data["entries"]]

    def bucket(self, path):
        """``(ignored, None, None)``, ``(mapped, entry name, restates link or None)`` or ``(unmapped, label, None)``."""
        if path.startswith(self.ignore):
            return (IGNORED, None, None)
        best = None
        for prefix, name, link in self.rules:
            if path.startswith(prefix) and (best is None or len(prefix) > len(best[0])):
                best = (prefix, name, link)
        if best is None:
            top = path.split("/", 1)[0] if "/" in path else "."
            return (UNMAPPED, f"unmapped:{top}", None)
        return (MAPPED, best[1], best[2])


def validate(data):
    """Raise RegistryError unless ``data`` is a registry this classifier accepts; return it."""
    if not isinstance(data, dict):
        raise RegistryError("the registry is not a JSON object")
    if not _text(data.get("draft_notice")):
        raise RegistryError("the registry has no draft_notice header")
    ignore = data.get("ignore")
    if not _text_list(ignore) or any(r not in ignore for r in REQUIRED_IGNORE):
        raise RegistryError(f"ignore must be a list that holds {list(REQUIRED_IGNORE)}")
    entries = data.get("entries")
    if not isinstance(entries, list) or not entries:
        raise RegistryError("the registry has no entries")
    names, seen = [], {}
    for i, entry in enumerate(entries):
        if not isinstance(entry, dict):
            raise RegistryError(f"entry {i} is not an object")
        for field in ENTRY_FIELDS:
            if not _text(entry.get(field)):
                raise RegistryError(
                    f"entry {i} ({entry.get('name')!r}) has an empty {field}"
                )
        if not _text_list(entry.get("prefixes")):
            raise RegistryError(
                f"entry {i} ({entry['name']!r}) has an empty prefix list"
            )
        names.append(entry["name"])
        for prefix in entry["prefixes"]:
            _claim_prefix(seen, prefix, entry["name"], ignore)
    if len(set(names)) != len(names):
        raise RegistryError("entry names are not unique")
    for i, link in enumerate(data.get("restates", [])):
        if (
            not isinstance(link, dict)
            or not _text(link.get("prefix"))
            or not _text_list(link.get("sources"))
        ):
            raise RegistryError(
                f"restates link {i} needs a prefix and a non-empty list of sources"
            )
        if link.get("entry") not in names:
            raise RegistryError(
                f"restates link {i} names an unknown entry {link.get('entry')!r}"
            )
        _claim_prefix(seen, link["prefix"], f"restates {link['prefix']}", ignore)
        if any(s.startswith(tuple(ignore)) for s in link["sources"]):
            raise RegistryError(f"restates link {i} lists an ignored path as a source")
    return data


def _claim_prefix(seen, prefix, owner, ignore):
    if prefix.startswith(tuple(ignore)):
        raise RegistryError(
            f"prefix {prefix!r} of {owner} lies under an ignored folder"
        )
    if prefix in seen:
        raise RegistryError(
            f"prefix {prefix!r} is held by both {seen[prefix]} and {owner}"
        )
    seen[prefix] = owner


def load_registry(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as err:
        raise RegistryError(f"cannot read the registry {path}: {err}") from err
    return Registry(data)


# ---- classification ----


def classify(paths, registry, change_paths=None):
    """Classify ``paths`` (one pull request, or a whole change when ``change_paths`` is None).

    ``change_paths`` is every path of the change (all linked pull requests); it decides whether a ``restates`` path
    touches a source. Returns the three accounting lists, the distinct entries and the unmapped labels.
    """
    paths = list(paths)
    touched = paths if change_paths is None else list(change_paths)
    mapped, ignored, unmapped, labels, entries, restated = [], [], [], set(), set(), []
    for path in paths:
        kind, name, link = registry.bucket(path)
        if kind == IGNORED:
            ignored.append(path)
        elif kind == UNMAPPED:
            unmapped.append(path)
            labels.add(name)
        else:
            mapped.append(path)
            if link is None:
                entries.add(name)
            else:
                counts = not any(t.startswith(tuple(link["sources"])) for t in touched)
                restated.append(
                    {"path": path, "entry": name, "counts": 1 if counts else 0}
                )
                if counts:
                    entries.add(name)
    return {
        "entries": sorted(entries),
        "entry_count": len(entries),
        "mapped": mapped,
        "ignored": ignored,
        "unmapped": unmapped,
        "unmapped_labels": sorted(labels),
        "restates": restated,
    }


def accounting(result, acquired):
    """The three bucket counts against the acquired paths: ``ok`` needs equal counts and equal path lists.

    A self-test of the classifier's own partition; ``classify_change`` adds the
    comparison with GitHub's changed-file count, which can see a lost path.
    """
    acquired = list(acquired)
    held = result["mapped"] + result["ignored"] + result["unmapped"]
    return {
        "acquired": len(acquired),
        "mapped": len(result["mapped"]),
        "ignored": len(result["ignored"]),
        "unmapped": len(result["unmapped"]),
        "ok": len(held) == len(acquired) and sorted(held) == sorted(acquired),
    }


def check_accounting(result, acquired):
    """Raise AccountingError unless mapped plus ignored plus unmapped equal the acquired paths."""
    acc = accounting(result, acquired)
    if not acc["ok"]:
        raise AccountingError(
            f"mapped {acc['mapped']} + ignored {acc['ignored']} + unmapped {acc['unmapped']} differ from "
            f"{acc['acquired']} acquired paths"
        )
    return acc


def structural_word(entry_count, flagged):
    """``complex`` for two or more entries or a security or data-migration flag, else ``not-complex``."""
    return COMPLEX if entry_count >= MIN_ENTRIES_FOR_COMPLEX or flagged else NOT_COMPLEX


def _word_of(basis, entry_count, flagged):
    """The structural word; a cut file list only counts when it already shows ``complex``."""
    word = structural_word(entry_count, flagged)
    return None if basis == "files-truncated" and word == NOT_COMPLEX else word


def flag_labels(labels):
    """The labels of ``FLAG_LABELS`` found among issue labels (case-insensitive), sorted."""
    return sorted(
        {str(label).strip().lower() for label in labels or []} & set(FLAG_LABELS)
    )


def classify_change(prs, registry, labels=()):
    """Classify the change of one claim.

    ``prs`` is a list of ``{"number", "paths", "files_truncated"}``, one per linked merged pull request,
    plus ``changed_files`` (GitHub's count) when it is stored.
    A pull request with ``files_truncated`` is counted separately: its check is ``truncated``, never ``pass``.
    """
    every = [p for pr in prs for p in pr["paths"]]
    whole = classify(every, registry)
    flags = flag_labels(labels)
    rows, labels_seen = [], set()
    for pr in prs:
        part = classify(pr["paths"], registry, every)
        acc = accounting(part, pr["paths"])
        # GitHub's own count, when the caller holds it: a path lost on the way shows here
        declared = pr.get("changed_files")
        ok = acc["ok"] and declared in (None, acc["acquired"])
        status = TRUNCATED if pr.get("files_truncated") else PASS if ok else FAIL
        rows.append(
            {
                "number": pr["number"],
                "acquired": acc["acquired"],
                "mapped": acc["mapped"],
                "ignored": acc["ignored"],
                "unmapped": acc["unmapped"],
                "files_truncated": bool(pr.get("files_truncated")),
                "check": status,
            }
        )
        labels_seen.update(part["unmapped_labels"])
    if not prs:
        basis, word = "no-linked-pr", (COMPLEX if flags else None)
    else:
        basis = (
            "files-truncated" if any(r["files_truncated"] for r in rows) else "paths"
        )
        word = _word_of(basis, whole["entry_count"], bool(flags))
    return {
        "entries": whole["entries"],
        "entry_count": whole["entry_count"],
        "flag_labels": flags,
        "structural": word,
        "basis": basis,
        "unmapped_labels": sorted(labels_seen),
        "prs": rows,
        "paths": {
            "acquired": sum(r["acquired"] for r in rows),
            "mapped": sum(r["mapped"] for r in rows),
            "ignored": sum(r["ignored"] for r in rows),
            "unmapped": sum(r["unmapped"] for r in rows),
        },
    }


def structural_of(sub):
    """The structural word a stored ``subsystems`` value implies (the same rule as ``classify_change``)."""
    if sub["basis"] == "no-linked-pr":
        return COMPLEX if sub["flag_labels"] else None
    return _word_of(sub["basis"], sub["entry_count"], bool(sub["flag_labels"]))
