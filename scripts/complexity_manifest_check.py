#!/usr/bin/env python3
"""Check the private manifest of the complexity test set (issue 1548). Read-only.

It fails when:
- a listed input file is missing or changed;
- the decision record is missing, unreadable, empty, repeats a code or does not match the fingerprint given here;
- the ids in "excluded" are not exactly the record's codes, or one of them is also in "cases";
- an excluded entry is on development or marked answered;
- a case on a held side (sealed or out-of-sample) is exposed or already has an answer;
- a work group sits on both sides of the split;
- an "exposed" or "reserved" mark is not exactly true or false;
- a reserved (December) entry is on development;
- a work group with any exposed mark and any reserved entry, counted or excluded, has a counted entry;
- --baseline is missing, or it or the exposure record does not match the fingerprint given here;
- --manifest-sha256 is given and the list's bytes do not match it;
- the list differs from the last accepted list in a way not allowed below;
- "eligibility_frozen" is not true or false, or it is true while a counted entry is reserved;
- the exposure record names a code that is not listed or, before the eligibility freeze, one not marked exposed;
- after the freeze, the exposure record names a work group with a counted held entry, or with both a reserved entry
  (counted or excluded) and a counted entry. No lock, freeze, packet release or read may then use the accepted list;
- with --lock, or on any frozen list, a counted case lists no evidence file, or one that "files" does not list, or a
  counted or excluded entry has a missing or wrong filing or claim record;
- the build that first sets the eligibility freeze changes anything else.

Related work: when any entry of a work group, excluded or counted, is marked exposed, every counted entry of that group
must be on development, and for that group only the excluded entries' sides are left out of the one-side test. An
excluded entry never moves, and no further case is excluded.

Compared with the last accepted list, "cases" and "excluded" together: no entry is added, dropped or regrouped, no
excluded entry returns to "cases", and no exposed or reserved mark turns false. A recorded case may go from "cases" to
"excluded" with the same group and side. The only change of side allowed is a counted entry going from a held side to
development, before the eligibility freeze, when the exposure record names a case of its work group and that case is
marked exposed. A reserved entry never moves. Once the accepted list has "eligibility_frozen": true, every entry, the
files map and that field stay as they were; later exposures, contaminated readings, sealed readings and references are
recorded outside the list.

An excluded entry marked exposed is reported as a flag and does not by itself fail the run. The output holds counts,
never a case id, a record number or a record ground.

List (kept outside version control):
  {"files": {"<path relative to the list>": "<sha256>"}, "eligibility_frozen": false,
   "cases":    [{"id": "", "group": "", "side": "development" | "sealed" | "out-of-sample",
                 "exposed": false, "answered": false, "reserved": false}],
   "excluded": [{the same fields; "side" is the held side the case had}]}

History records, one "filing" and one "claim" on every counted and excluded entry (their "eligible" value is counted by
stage on every run; the rest is checked with --lock and on a frozen list):
  filing: {"instant", "evidence", "scope_class", "source_class", "eligible", "reason", "checker"}
  claim:  {"instant", "evidence", "scope_class", "time_proven", "eligible", "reason", "checker"}
  scope_class:  same | reduced | expanded | substituted | unfinished | unproven
  source_class: trusted original | never edited | unproven
  eligible and time_proven are true or false; evidence and checker are non-empty text.
  reason: null when eligible, else failed-condition | no-work | never-claimed (claim only).
  never-claimed: only with time_proven false and instant null. The reason is an assertion, not proof: the check cannot
    tell it from a history nobody could read. That the issue's full recorded history, edited and deleted comments
    included, is complete and shows no claim marker, assignment or linked branch is checked separately before any use.
    Without that proof no real case is excluded as never-claimed (protocol rule P3.13). An unknown claim time or history
    is not a reason: with no other disqualifying reason the case stays eligible and counted.
  instant: text; null only when unproven (source_class "unproven", or time_proven false).
  gap_reason: private text, required when scope_class is not "same" or the record is unproven.
A counted case also names its evidence, "files": ["<a path in the list's files map>"]; a no-work case names its scope
record. --lock is for the pilot list lock, the membership lock and the final freeze.

Decision record (frozen) and exposure record (cumulative, made apart from the list builder); only "cases[].code" is
read:
  {"cases": [{"code": "", "number": 0, "ground": ""}]}

Usage:
  uv run python scripts/complexity_manifest_check.py <list.json> --decision <record.json> <sha256>
      --baseline <last-accepted.json> <sha256> [--exposure <record.json> <sha256>] [--manifest-sha256 <sha256>]
      [--lock]

Each <sha256> is the fingerprint of a file's original bytes, taken from the custodian's records (the decision record's
from the opening record), never from a file read at run time. Once an exposure record exists, every later run is given
the cumulative record. A list with no accepted predecessor does not pass.

The counts printed are list entries, not final-set sizes. They are internal only and never published.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HELD = ("sealed", "out-of-sample")
SIDES = ("development", *HELD)
STAGES = ("filing", "claim")
SCOPE_CLASSES = (
    "same",
    "reduced",
    "expanded",
    "substituted",
    "unfinished",
    "unproven",
)
SOURCE_CLASSES = ("trusted original", "never edited", "unproven")
REASONS = {
    "filing": ("failed-condition", "no-work"),
    "claim": ("failed-condition", "no-work", "never-claimed"),
}


def pinned_bytes(path: Path, sha256: str) -> bytes:
    """A file's original bytes, only when they match the fingerprint.

    Raises ValueError with words that follow the file's role and are safe to print.
    """
    try:
        raw = path.read_bytes()
    except OSError:
        raise ValueError("is missing or unreadable") from None
    if hashlib.sha256(raw).hexdigest() != sha256.lower():
        raise ValueError("does not match its fingerprint")
    return raw


def record_codes(path: Path, sha256: str) -> set[str]:
    """The codes of a decision or exposure record, trusted only when it matches its fingerprint."""
    raw = pinned_bytes(path, sha256)
    try:
        codes = [item["code"] for item in json.loads(raw)["cases"]]
    except (ValueError, KeyError, TypeError):
        codes = []
    if not codes or not all(isinstance(code, str) and code for code in codes):
        raise ValueError("is not a non-empty list of coded cases")
    if len(set(codes)) != len(codes):
        raise ValueError("repeats a code")
    return set(codes)


def _well_formed(entry: object) -> bool:
    return isinstance(entry, dict) and all(
        isinstance(entry.get(key), str) and entry[key]
        for key in ("id", "group", "side")
    )


def _unchanged(path: Path, digest: object) -> bool:
    try:
        return (
            path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == digest
        )
    except OSError:
        # The error text would print the file's path, which may name a case.
        return False


def problems(manifest: dict, root: Path, codes: set[str]) -> list[str]:
    cases = manifest.get("cases") or []
    excluded = manifest.get("excluded", [])
    files = manifest.get("files") or {}
    if not (
        isinstance(cases, list)
        and isinstance(excluded, list)
        and isinstance(files, dict)
    ):
        return ["the manifest is malformed"]
    if not cases or not files:
        return ["the manifest lists no cases or no files"]
    entries = [*cases, *excluded]
    malformed = sum(not _well_formed(e) for e in entries)
    if malformed:
        return [f"{malformed} entry(ies) lack a text id, group or side"]
    out = []
    frozen = manifest.get("eligibility_frozen", False)
    if not isinstance(frozen, bool):
        out.append("eligibility_frozen is not true or false")
    elif frozen and any(c.get("reserved") is True for c in cases):
        out.append(
            "frozen with a counted reserved case: the December route is not yet defined"
        )
    changed = sum(not _unchanged(root / name, digest) for name, digest in files.items())
    if changed:
        out.append(f"{changed} input file(s) missing or changed")
    if len({e["id"] for e in entries}) != len(entries):
        out.append("a case is listed twice")
    # No counts in the three membership messages: they could show the size of the set.
    if {e["id"] for e in excluded} != codes:
        out.append("the excluded cases differ from the decision record")
    if codes & {c["id"] for c in cases}:
        out.append("an excluded case appears in cases")
    if any(e["side"] == "development" for e in excluded):
        out.append("an excluded case is on development")
    if any(e.get("answered") is not False for e in excluded):
        out.append("an excluded case is not marked unanswered")
    if any(e["side"] not in SIDES for e in entries):
        out.append("a case has an unknown side")
    for mark in ("exposed", "reserved"):
        unmarked = sum(not isinstance(e.get(mark), bool) for e in entries)
        if unmarked:
            out.append(f"{unmarked} case(s) have no true or false {mark} mark")
    reserved_moved = sum(
        e.get("reserved") is True and e["side"] == "development" for e in entries
    )
    if reserved_moved:
        out.append(f"{reserved_moved} reserved case(s) are on development")
    exposed = {e["group"] for e in entries if e.get("exposed") is True}
    reserved = {e["group"] for e in entries if e.get("reserved") is True}
    stopped = exposed & reserved & {c["group"] for c in cases}
    if stopped:
        out.append(
            f"{len(stopped)} work group(s) hold exposed December work and a counted case:"
            " stop for the authority that reserved December"
        )
    sides: dict[str, set[str]] = {}
    for e in [*cases, *(e for e in excluded if e["group"] not in exposed)]:
        sides.setdefault(e["group"], set()).add(e["side"])
    crossing = sum(len(v) > 1 for v in sides.values())
    if crossing:
        out.append(f"{crossing} work group(s) cross the split")
    held = [c for c in cases if c["side"] in HELD]
    for key, label in (("exposed", "exposed"), ("answered", "already answered")):
        count = sum(c.get(key) is not False for c in held)
        if count:
            out.append(f"{count} held case(s) are {label}")
    related = sum(c.get("exposed") is False and c["group"] in exposed for c in held)
    if related:
        out.append(f"{related} held case(s) are related to an exposed case")
    return out


def _entries(manifest: dict, name: str) -> list[dict]:
    found = manifest.get(name)
    return [e for e in found if _well_formed(e)] if isinstance(found, list) else []


def _listed(manifest: dict) -> dict[str, tuple[str, dict]]:
    """Each entry's section and fields by id, over "cases" and "excluded" together."""
    return {
        e["id"]: (name, e)
        for name in ("cases", "excluded")
        for e in _entries(manifest, name)
    }


def _all_but_the_freeze(manifest: dict) -> str:
    """Everything a list holds apart from the freeze field, as text, whatever the order of its entries."""
    rest = {
        key: value
        for key, value in manifest.items()
        if key not in ("eligibility_frozen", "cases", "excluded")
    }
    return json.dumps([rest, _listed(manifest)], sort_keys=True)


def _text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _wrong_fields(stage: str, block: dict) -> list[str]:
    """The names of a history record's missing or wrong fields. Values are never returned."""
    if stage == "filing":
        proof = "source_class"
        proof_ok = block.get(proof) in SOURCE_CLASSES
        unproven = block.get(proof) == "unproven"
    else:
        proof = "time_proven"
        proof_ok = isinstance(block.get(proof), bool)
        unproven = block.get(proof) is False
    wrong = [] if proof_ok else [proof]
    if block.get("scope_class") not in SCOPE_CLASSES:
        wrong.append("scope_class")
    wrong += [key for key in ("evidence", "checker") if not _text(block.get(key))]
    instant = block.get("instant")
    if "instant" not in block or not (_text(instant) or (instant is None and unproven)):
        wrong.append("instant")
    eligible, reason = block.get("eligible"), block.get("reason")
    if not isinstance(eligible, bool):
        wrong.append("eligible")
    if (
        "reason" not in block
        or (eligible is True and reason is not None)
        or (eligible is False and reason not in REASONS[stage])
        # A claim that never happened has no time. Whether the full history shows that is not in the record.
        or (reason == "never-claimed" and not (unproven and instant is None))
    ):
        wrong.append("reason")
    gap = block.get("gap_reason")
    needed = unproven or block.get("scope_class") != "same"
    if (needed or gap is not None) and not _text(gap):
        wrong.append("gap_reason")
    return wrong


def history_problems(manifest: dict) -> list[str]:
    """What a lock or the eligibility freeze needs from each entry, on top of the checks of every run."""
    files = manifest.get("files")
    files = files if isinstance(files, dict) else {}
    cases = _entries(manifest, "cases")
    out = []
    without = 0
    for case in cases:
        named = case.get("files")
        without += not (
            isinstance(named, list)
            and named
            and all(isinstance(name, str) and name in files for name in named)
        )
    if without:
        out.append(f"{without} case(s) lack an evidence file listed in the files map")
    entries = cases + _entries(manifest, "excluded")
    for stage in STAGES:
        blocks = [e.get(stage) for e in entries]
        if missing := sum(not isinstance(block, dict) for block in blocks):
            out.append(f"{missing} entry(ies) have no {stage} record")
        wrong: Counter[str] = Counter()
        for block in blocks:
            if isinstance(block, dict):
                wrong.update(_wrong_fields(stage, block))
        out.extend(
            f"{count} {stage} record(s) have a missing or wrong {field}"
            for field, count in wrong.items()
        )
    return out


def accepted_list(path: Path, sha256: str) -> dict:
    """The last accepted list, trusted only when it matches the custodian's fingerprint."""
    raw = pinned_bytes(path, sha256)
    try:
        old = json.loads(raw.decode("utf-8"))
    except ValueError:
        old = None
    if not (
        isinstance(old, dict)
        and isinstance(old.get("cases"), list)
        and isinstance(old.get("excluded", []), list)
        and isinstance(old.get("files"), dict)
        and isinstance(old.get("eligibility_frozen", False), bool)
    ):
        raise ValueError("is malformed")
    entries = [*old["cases"], *old.get("excluded", [])]
    if not (
        all(_well_formed(e) for e in entries)
        and len({e["id"] for e in entries}) == len(entries)
        # An older list may lack a mark; a mark that is there must be true or false.
        and all(
            isinstance(e.get(mark, False), bool)
            for e in entries
            for mark in ("exposed", "reserved")
        )
    ):
        raise ValueError("is malformed")
    return old


def changes(manifest: dict, baseline: dict, named: set[str]) -> list[str]:
    """What differs from the last accepted list and is not allowed. "named" holds the exposure record's codes."""
    new, old = _listed(manifest), _listed(baseline)
    frozen = baseline.get("eligibility_frozen", False)
    out = []
    if added := len(new.keys() - old.keys()):
        out.append(f"{added} entry(ies) are not in the last accepted list")
    if dropped := len(old.keys() - new.keys()):
        out.append(f"{dropped} entry(ies) of the last accepted list are missing")
    if unlisted := len(named - new.keys()):
        out.append(f"{unlisted} code(s) of the exposure record are not in the list")
    named_entries = [new[case_id][1] for case_id in named & new.keys()]
    exposed_named = {e["group"] for e in named_entries if e.get("exposed") is True}
    if not frozen:
        if unmarked := sum(e.get("exposed") is not True for e in named_entries):
            out.append(f"{unmarked} case(s) named as exposed are not marked exposed")
    counts: Counter[str] = Counter()
    for case_id in new.keys() & old.keys():
        (section, entry), (old_section, before) = new[case_id], old[case_id]
        counts["are regrouped"] += entry["group"] != before["group"]
        counts["left the excluded list for cases"] += (
            old_section == "excluded" and section == "cases"
        )
        if entry["side"] != before["side"]:
            exposure_move = (
                not frozen
                and section == old_section == "cases"
                and before["side"] in HELD
                and entry["side"] == "development"
                and entry["group"] == before["group"]
                and entry["group"] in exposed_named
                and before.get("reserved") is not True
                and entry.get("reserved") is False
            )
            counts["changed side without a permitted reason"] += not exposure_move
        for mark in ("exposed", "reserved"):
            counts[f"lost a true {mark} mark"] += (
                before.get(mark) is True and entry.get(mark) is not True
            )
        # Compared as JSON text so that 1 does not pass for true.
        counts["changed after the eligibility freeze"] += frozen and (
            section != old_section
            or json.dumps(entry, sort_keys=True) != json.dumps(before, sort_keys=True)
        )
    out.extend(f"{count} entry(ies) {what}" for what, count in counts.items() if count)
    if not frozen:
        if manifest.get("eligibility_frozen") is True:
            if _all_but_the_freeze(manifest) != _all_but_the_freeze(baseline):
                out.append(
                    "the build that sets the eligibility freeze changes something else"
                )
        return out
    if manifest.get("eligibility_frozen") is not True:
        out.append("the eligibility freeze of the last accepted list is unset")
    if manifest.get("files") != baseline.get("files"):
        out.append("the evidence files differ from the frozen list")
    counted = [e for section, e in new.values() if section == "cases"]
    held = {e["group"] for e in counted if e["side"] in HELD}
    reserved = {e["group"] for _, e in new.values() if e.get("reserved") is True}
    december = reserved & {e["group"] for e in counted}
    stopped = {e["group"] for e in named_entries} & (held | december)
    if stopped:
        out.append(
            f"{len(stopped)} work group(s) exposed after the freeze hold held or December work:"
            " no lock, freeze, packet release or read may use the last accepted list"
        )
    return out


def _by_side(entries: list[dict]) -> dict[str, int]:
    # An unknown side value is never echoed: it could hold anything.
    return dict(
        Counter(e["side"] if e["side"] in SIDES else "unknown" for e in entries)
    )


def _by_stage(entries: list[dict], stage: str) -> dict[str, int]:
    found: Counter[str] = Counter()
    for e in entries:
        block = e.get(stage)
        eligible = block.get("eligible") if isinstance(block, dict) else None
        status = "unstated"
        if isinstance(eligible, bool):
            status = "eligible" if eligible else "ineligible"
        side = e["side"] if e["side"] in SIDES else "unknown"
        found[f"{side} {status}"] += 1
    return dict(sorted(found.items()))


def _history_counts(entries: list[dict], stage: str) -> tuple[dict, dict]:
    """A stage's counts by scope class and by ineligibility reason. An unknown value is never echoed."""
    scopes: Counter[str] = Counter()
    reasons: Counter[str] = Counter()
    for e in entries:
        block = e.get(stage)
        block = block if isinstance(block, dict) else {}
        scope, reason = block.get("scope_class"), block.get("reason")
        scopes[scope if scope in SCOPE_CLASSES else "unknown"] += 1
        if block.get("eligible") is False:
            reasons[reason if reason in REASONS[stage] else "unknown"] += 1
    return dict(sorted(scopes.items())), dict(sorted(reasons.items()))


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
    )
    parser.add_argument("list", type=Path)
    for option in ("--decision", "--baseline", "--exposure"):
        parser.add_argument(option, nargs=2, metavar=("FILE", "SHA256"))
    parser.add_argument("--manifest-sha256", metavar="SHA256")
    parser.add_argument("--lock", action="store_true")
    args = parser.parse_args(argv)
    for option, given in (("--decision", args.decision), ("--baseline", args.baseline)):
        if not given:
            print(f"FAIL: {option} <file> <sha256> is required")
            return 1
    role = "decision record"
    try:
        codes = record_codes(Path(args.decision[0]), args.decision[1])
        role = "last accepted list"
        baseline = accepted_list(Path(args.baseline[0]), args.baseline[1])
        role = "exposure record"
        named = set()
        if args.exposure:
            named = record_codes(Path(args.exposure[0]), args.exposure[1])
        role = "list"
        if args.manifest_sha256 is None:
            raw = args.list.read_bytes()
        else:
            raw = pinned_bytes(args.list, args.manifest_sha256)
    except OSError:
        print("FAIL: the list is missing or unreadable")
        return 1
    except ValueError as error:
        # Every ValueError raised above carries this script's own words.
        print(f"FAIL: the {role} {error}")
        return 1
    try:
        manifest = json.loads(raw.decode("utf-8"))
    except ValueError:
        # A parser's error text is never printed: it can quote the list.
        manifest = None
    if not isinstance(manifest, dict):
        print("FAIL: the list is missing or unreadable")
        return 1
    found = problems(manifest, args.list.parent, codes)
    found += changes(manifest, baseline, named)
    complete = args.lock or manifest.get("eligibility_frozen") is True
    if complete:
        found += history_problems(manifest)
    files = manifest.get("files")
    counted = _entries(manifest, "cases")
    excluded = _entries(manifest, "excluded")
    print("files:", len(files) if isinstance(files, dict) else 0)
    print("INTERNAL ONLY, never publish. List entries, not final-set sizes.")
    for when, entries in (
        ("before (cases and excluded)", counted + excluded),
        ("after (cases)", counted),
    ):
        print(f"{when} by side:", _by_side(entries))
        for stage in STAGES:
            print(f"{when} by {stage}:", _by_stage(entries, stage))
            if complete:
                scopes, reasons = _history_counts(entries, stage)
                print(f"{when} {stage} by scope class:", scopes)
                print(f"{when} {stage} by ineligibility reason:", reasons)
    flagged = sum(e.get("exposed") is True or e["id"] in named for e in excluded)
    if flagged:
        print(f"FLAG: {flagged} excluded case(s) are exposed")
    for line in found:
        print("FAIL:", line)
    if not found:
        print("OK")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
