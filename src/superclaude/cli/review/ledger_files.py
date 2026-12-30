"""Several reviewed files (review-ledger/2): the file list, known files and a finding's file and lines."""

from __future__ import annotations

from pathlib import Path, PurePosixPath
from typing import Mapping, Sequence

from superclaude.cli.review import findings as fnd
from superclaude.cli.review import ledger as led
from superclaude.cli.review.ledger import LedgerError, sha256_text


def _norm(path: str) -> str:
    return PurePosixPath(path).as_posix()


def read_file_list(list_path: str, *, deletions: bool) -> dict[str, str | None]:
    """'path<TAB>content path' lines as {repo path: text, or None for '-' when deletions are allowed}."""
    try:
        lines = Path(list_path).read_bytes().decode("utf-8").splitlines()
    except (OSError, UnicodeDecodeError) as exc:
        raise LedgerError(f"cannot read file list {list_path}: {exc}") from exc
    out: dict[str, str | None] = {}
    for number, line in enumerate(lines, 1):
        where = f"{list_path} line {number}"
        if line.count("\t") != 1:
            raise LedgerError(f"{where}: needs exactly one tab")
        name, content = line.split("\t")
        error = fnd.check_citation_shape(
            {"role": "source", "path": name, "line_start": 1, "line_end": 1}
        )
        if error or _norm(name) == ".":
            raise LedgerError(f"{where}: the path must be repo-relative, without '..'")
        path = _norm(name)
        if path in out:
            raise LedgerError(f"{where}: {path} is listed twice")
        if content == "-":
            if not deletions:
                raise LedgerError(f"{where}: '-' is only allowed in a new list")
            out[path] = None
            continue
        try:
            # read_bytes keeps line endings, so the hash matches the file as reviewed
            out[path] = (Path(list_path).parent / content).read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            raise LedgerError(f"{where}: cannot read {content}: {exc}") from exc
    if not out:
        raise LedgerError(f"{list_path} is empty")
    return out


def newest(ledger: dict) -> dict[str, str | None]:
    """The newest stored sha256 of every path; None means deleted."""
    out: dict[str, str | None] = {}
    for rnd in ledger["rounds"]:
        out.update(rnd.get("files", {}))
        out.update(rnd.get("revised", {}))
    return out


def known_files(ledger: dict) -> dict[str, str]:
    """The files a later round or revision has to name, with their newest sha256."""
    return {p: h for p, h in newest(ledger).items() if h is not None}


def digest(files: Mapping[str, str | None]) -> str:
    """One sha256 over the sorted 'path, hash' lines of a round."""
    return sha256_text("".join(f"{p}\t{files[p] or '-'}\n" for p in sorted(files)))


def hashes(texts: Mapping[str, str]) -> dict[str, str]:
    return {p: sha256_text(t) for p, t in texts.items()}


def copies(texts: Mapping[str, str], quote: str) -> list[tuple[str, tuple[int, int]]]:
    """Every distinct place (file, line range) where the quote occurs."""
    return list(
        dict.fromkeys((p, s) for p, t in texts.items() for s in fnd.locate(t, quote))
    )


def _place_of(
    finding: dict, texts: Mapping[str, str]
) -> tuple[str | None, tuple[int, int] | None]:
    """(file, lines) of a finding; either is None when the finding does not settle it."""
    cited = [
        (_norm(c["path"]), c)
        for c in finding.get("citations") or []
        if _norm(c["path"]) in texts
    ]
    cited_paths = {p for p, _ in cited}
    anchor = finding.get("anchor")
    if anchor is None:
        if len(cited) != 1:
            return None, None
        path, cit = cited[0]
        if not cit.get("quote"):
            return path, None
        cache = {path: ("ok", texts[path].splitlines())}
        flag, _ = fnd.check_citation_file(
            {**cit, "path": path}, set(texts), Path(), cache
        )
        if flag:
            return None, None
        return path, (cit["line_start"] - 1, cit["line_end"])
    found = copies(texts, anchor)
    if len(found) == 1:
        return found[0]
    if not found:
        return (next(iter(cited_paths)) if len(cited_paths) == 1 else None), None
    overlapped = [
        (p, s)
        for p, s in found
        if any(
            cp == p and s[0] < c["line_end"] and c["line_start"] - 1 < s[1]
            for cp, c in cited
        )
    ]
    holders = {p for p, _ in found}
    if len(overlapped) == 1 and not (holders & cited_paths) - {overlapped[0][0]}:
        return overlapped[0]
    return (next(iter(holders)) if len(holders) == 1 else None), None


def bind(finding: dict, texts: Mapping[str, str]) -> dict:
    """fnd.annotate for several files: sets path, span, path2, span2 and the quote used for comparison."""
    path, span = _place_of(finding, texts)
    second = copies(texts, finding["anchor2"]) if finding.get("anchor2") else []
    path2, span2 = second[0] if len(second) == 1 else (None, None)
    quote = finding.get("anchor")
    if quote is None:
        quote = next(
            (
                c.get("quote")
                for c in finding.get("citations") or []
                if _norm(c["path"]) in texts
            ),
            None,
        )
    out = fnd.annotate(finding, texts[path] if path else "")
    out.update(
        path=path,
        span=span,
        path2=path2,
        span2=span2,
        quote=fnd.flat(quote) if quote else None,
        fp=None,
    )
    return out


def check_round(ledger: dict, texts: Mapping[str, str]) -> None:
    """Refuse a round that leaves out a known file or lists one that changed since it was last stored."""
    stored = newest(ledger)
    for path, value in stored.items():
        if value is not None and path not in texts:
            raise LedgerError(
                f"{path} is a known file and is missing from the list; the ledger was not changed"
            )
    for path, text in texts.items():
        if path in stored and stored[path] != sha256_text(text):
            state = "deleted" if stored[path] is None else "different"
            raise LedgerError(
                f"{path} was last stored as {state}; run `ledger revise` first"
            )


def _equal(a: str | None, b: str | None) -> bool:
    return a is not None and a == b


def _accepts(row: dict, finding: dict) -> bool:
    """A match, with equal quotes needed to lower a blocking row or to take in a deferred one."""
    if not fnd.same_defect(finding, led._view(row)):
        return False
    if _equal(finding["quote"], row.get("quote")):
        return True
    lowers = row["blocking"] and not finding["blocking"]
    return not lowers and row["status"] != "deferred"


def _lead(group: list[dict]) -> dict:
    """The finding a row takes its file, lines and quote from."""
    located = [m for m in group if m["path"] and m["span"]]
    return next((m for m in located if m["blocking"]), (located or group)[0])


def _position(finding: dict) -> dict:
    return {
        "path": finding["path"],
        "span": list(finding["span"]) if finding["span"] else None,
        "path2": finding["path2"],
        "span2": list(finding["span2"]) if finding["span2"] else None,
        "quote": finding["quote"],
        "anchor": finding.get("anchor"),
        "anchor2": finding.get("anchor2"),
    }


def _members(group: list[dict], n: int) -> list[dict]:
    return [
        {
            "round": n,
            "reviewer_id": m["_reviewer"],
            "fid": m["id"],
            "blocking": bool(m["blocking"]),
        }
        for m in group
    ]


def place(ledger: dict, findings: list[dict], texts: Mapping[str, str], n: int) -> dict:
    """Put the bound findings of round n on rows of a review-ledger/2.

    Each finding is compared with the rows as they stood before the round; only then do the rows change.
    """
    rows = list(ledger["rows"])
    recorded: dict[str, list[dict]] = {}  # located findings a row takes in
    accepted: dict[str, list[dict]] = {}  # waiting rows any finding matches
    joined: dict[str, list[dict]] = {}  # findings without lines, on rows without lines
    unmatched: list[dict] = []
    alone: dict[object, list[dict]] = {}
    for i, f in enumerate(findings):
        if f["path"] and f["span"]:
            hits = [r for r in rows if _accepts(r, f)]
            if hits:
                recorded.setdefault(hits[0]["lid"], []).append(f)
            else:
                unmatched.append(f)
        else:
            places = copies(texts, f["quote"]) if f["quote"] else []
            hits = [
                r
                for r in rows
                if r["status"] == "resolved_check"
                and any(_accepts(r, {**f, "path": p, "span": s}) for p, s in places)
            ]
            row = next(
                (
                    r
                    for r in rows
                    if not r.get("span")
                    and r.get("path") == f["path"]
                    and _equal(f["quote"], r.get("quote"))
                ),
                None,
            )
            if row:
                joined.setdefault(row["lid"], []).append(f)
            else:
                key = (f["path"], f["quote"]) if f["quote"] else i
                alone.setdefault(key, []).append(f)
        for r in hits:
            if r["status"] == "resolved_check":
                accepted.setdefault(r["lid"], []).append(f)
    fresh = fnd.cluster(unmatched) + list(alone.values())

    out: dict = {
        "new": [],
        "refound": [],
        "regressed": [],
        "clusters": [],
        "_members": {},
        "_reopened_by": {},
    }
    for row in rows:
        lid = row["lid"]
        taken, extra = recorded.get(lid, []), joined.get(lid, [])
        matched = accepted.get(lid, [])
        group = taken + extra
        if not group and not matched:
            continue
        waiting = row["status"] == "resolved_check"
        if taken:
            row.update(_position(_lead(taken)))
            row["blocking"] = any(
                m["blocking"] for m in (matched if waiting else taken)
            )
        elif matched:
            row["blocking"] = any(m["blocking"] for m in matched)
        if extra:  # joining raises the blocking value and never lowers it
            row["blocking"] = row["blocking"] or any(m["blocking"] for m in extra)
        event = "refound"
        if waiting or (group and row["status"] == "resolved"):
            row["status"] = event = "regressed"
            out["regressed"].append(lid)
        entry: dict = {"round": n, "event": event}
        if group:
            row["members"].extend(_members(group, n))
            row["severity_max"] = max(
                [row["severity_max"], *[m["severity"] for m in group]],
                key=lambda s: led._SEV_RANK[s],
            )
            row["confidence"] = led._confidence(row)
            out["_members"][lid] = group
            out["refound"].append(lid)
            out["clusters"].append(_cluster(lid, event, group))
        row["history"].append(entry)
    for group in fresh:
        lead = _lead(group)
        row = {
            "lid": f"L{len(ledger['rows']) + 1}",
            "fp": None,
            "blocking": any(m["blocking"] for m in group),
            "severity_max": max(
                (m["severity"] for m in group), key=lambda s: led._SEV_RANK[s]
            ),
            "category": group[0]["category"],
            "confidence": "single",
            "status": "open",
            **_position(lead),
            "refs": sorted({t for m in group for t in m["refs_norm"]}),
            "claim": lead["claim"],
            "members": _members(group, n),
            "history": [{"round": n, "event": "opened"}],
        }
        if row["anchor"] is None:
            row["location"] = led._citation_text(lead)
        row["confidence"] = led._confidence(row)
        ledger["rows"].append(row)
        out["new"].append(row["lid"])
        out["_members"][row["lid"]] = group
        out["clusters"].append(_cluster(row["lid"], "opened", group))
    # name the findings that reopened a row another row recorded
    opened = {id(m): lid for lid, group in out["_members"].items() for m in group}
    for lid, matched in accepted.items():
        own = {id(m) for m in out["_members"].get(lid, [])}
        names = [
            f"{m['_reviewer']} ({m['id']}), recorded on {opened[id(m)]}"
            for m in matched
            if id(m) not in own
        ]
        if names:
            out["_reopened_by"][lid] = names
    return out


def _cluster(lid: str, event: str, group: list[dict]) -> dict:
    return {
        "lid": lid,
        "event": event,
        "members": [
            {
                "reviewer_id": m["_reviewer"],
                "fid": m["id"],
                "blocking": bool(m["blocking"]),
            }
            for m in group
        ],
    }


def _check_revision(ledger: dict, old: Mapping, new: Mapping) -> None:
    """Refuse a revision whose two lists do not start from what the ledger has stored."""
    stored, known = newest(ledger), known_files(ledger)
    missing = sorted(set(known) - set(new))
    if missing:
        raise LedgerError(
            f"known files missing from the new list: {', '.join(missing)}; the ledger was not changed"
        )
    before = hashes(old)
    if before == known:
        return
    after = {p: None if t is None else sha256_text(t) for p, t in new.items()}
    if all(p in stored and stored[p] == h for p, h in after.items()):
        raise LedgerError("this revision is already recorded")
    differ = sorted(p for p in {*before, *known} if before.get(p) != known.get(p))
    raise LedgerError(
        f"the old list does not match the stored files: {', '.join(differ)}; "
        "the ledger was not changed"
    )


def revise(ledger: dict, old: Mapping, new: Mapping, fixmap: Sequence[dict]) -> dict:
    """Apply a revision of several files to a review-ledger/2.

    old: {path: text} of every known file; new: {path: text, or None for deleted}, additions allowed.
    """
    if ledger["schema"] != led.SCHEMA_FILES:
        raise LedgerError(
            f"a {ledger['schema']} ledger is revised with --old and --new"
        )
    if not ledger["rounds"]:
        raise LedgerError("no review round has been merged yet")
    # shortcut: once every known file is deleted the old list would be empty, which is refused;
    # allow an empty old list if a review ever removes all of its files.
    _check_revision(ledger, old, new)
    stored, known = newest(ledger), known_files(ledger)
    ops = {
        p: fnd.opcodes(old[p], new[p])
        for p in known
        if new[p] is not None and new[p] != old[p]
    }
    deleted = sorted(p for p in known if new[p] is None)
    added = sorted(p for p, t in new.items() if t is not None and p not in known)
    gone = {p for p, h in stored.items() if h is None}
    # a file that comes back: the old lines describe a text the ledger no longer has
    for row in ledger["rows"]:
        for path, span in (("path", "span"), ("path2", "span2")):
            if row[path] in gone and row[path] in added:
                row[span] = None

    def hit(path: str | None, span: Sequence[int] | None) -> bool:
        if not span:
            return False
        if path in deleted or (path in gone and path not in added):
            return True
        return fnd.hunks_touch(span, ops.get(path, ()))

    out = led.mark_fixed(
        ledger,
        fixmap,
        lambda r: (
            bool(r["path"] and r["span"])
            and (hit(r["path"], r["span"]) or hit(r["path2"], r["span2"]))
        ),
    )
    for row in ledger["rows"]:
        for path, span in (("path", "span"), ("path2", "span2")):
            if row[path] in ops:
                mapped = fnd.map_span(row[span], ops[row[path]])
                row[span] = list(mapped) if mapped else None
    revised = ledger["rounds"][-1].setdefault("revised", {})
    revised.update({p: sha256_text(new[p]) for p in [*ops, *added]})
    revised.update(dict.fromkeys(deleted))
    return {**out, "added": added, "deleted": deleted}
