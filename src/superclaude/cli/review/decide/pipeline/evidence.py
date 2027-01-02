"""`review decide evidence`: re-fetch every quotation and check each label (spec sections 3, 4).

`evidence.json` in the run folder: `{"entries": [...], "searched": [{"source", "note"}]}`.
An entry is dropped, and logged under `dropped`, when a field is missing or unknown; its snapshot
is outside `snapshots/` or changed; its quotation is not inside the cited lines (same words, any
spacing); its source is outside what the run may read; its free text states a conclusion; or its
owner label has no owner-origin route. A record row or a login alone never gives an owner label.
Every source the request names needs a kept quotation or a `searched` line.

The routes of an owner label: the saved copy is the owner's chat message as the request holds it;
or it is the body of the owner-listed comment, which the script reads from GitHub itself; or the
quotation is in a record entry whose own state maps to that label and which cites one of the two.
Limits: only issue and pull-request conversation comments are read, so an inline review comment
gives no owner label; a state word left out of `legend-map.json` goes unnoticed (the verifier
stage checks the mapping).

Exit 0: everything is kept. Exit 20: this run dropped an entry. Exit 1: a named source is not
covered, or a listed comment could not be read (`evidence.json` is then left as it was).
Exit 2: the input cannot be read.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

from superclaude.cli.engine.digest import sha256_hex
from superclaude.cli.review import findings
from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.pipeline import legend as lg

EVIDENCE_FILE = "evidence.json"
SNAPSHOTS = "snapshots"
FORK_URL = "https://github.com/IronbellyOrg/IronClaude/"
REQUIRED = (
    "id",
    "source",
    "snapshot",
    "digest",
    "retrieved_at",
    "location",
    "quotation",
    "speaker",
    "source_type",
    "questions",
    "label",
)
OPTIONAL = ("record", "state_word", "origin_ref", "contradiction")
FREE_TEXT = ("speaker", "source_type", "contradiction")  # a quotation is never searched
CONCLUSION = re.compile(r"\b(recommend\w*|should|better|decided)\b", re.I)


def named_sources(request: dict[str, Any]) -> list[str]:
    names = list(request.get("sources") or [])
    names += [
        r["path"]
        for r in request.get("records") or []
        if isinstance(r, dict) and r.get("path")
    ]
    for decision in request.get("decisions") or []:
        names += decision.get("source_refs") or []
    return list(dict.fromkeys(str(n) for n in names))


def same_source(named: str, source: str) -> bool:
    if named == source:
        return True
    if named.startswith("/") and source.startswith("/"):
        return Path(named).resolve() == Path(source).resolve()
    number = named.lstrip("#")
    return number.isdigit() and source in (
        number,
        f"#{number}",
        f"{FORK_URL}issues/{number}",
        f"{FORK_URL}pull/{number}",
    )


def allowed_source(source: str, root: Path, named: list[str], origins: dict) -> bool:
    """A file under the root, the fork, a listed owner source, or what the caller named."""
    if any(same_source(n, source) for n in named):
        return True
    if source.startswith("/"):
        return Path(source).resolve().is_relative_to(root)
    if source.startswith(("chat:", "comment:")):
        return source.split(":", 1)[1] in origins
    return source.startswith(FORK_URL) or source.lstrip("#").isdigit()


class FetchFailed(Exception):
    pass


GH_TIMEOUT_S = 60


def comment_body(ref: str) -> str:
    """The listed comment as GitHub holds it; empty when there is no such comment."""
    if not re.fullmatch(r"[0-9]+", ref):
        return ""
    path = f"repos/{contract.REPO}/issues/comments/{ref}"
    try:
        done = subprocess.run(  # one fixed read; the number is checked above
            ["gh", "api", path],
            capture_output=True,
            text=True,
            timeout=GH_TIMEOUT_S,
            check=False,
        )
        if done.returncode == 0:
            return str(json.loads(done.stdout).get("body") or "")
    except Exception as exc:  # gh missing, refused, timed out or not JSON
        raise FetchFailed(f"E-GH: comment {ref}: {type(exc).__name__}") from None
    if "HTTP 404" in done.stderr:
        return ""
    raise FetchFailed(f"E-GH: comment {ref}: gh exited {done.returncode}")


def owner_route(
    entry: dict[str, Any], origins: dict[str, dict], text: str, row: str | None
) -> bool:
    """Spec section 3: the quoted text is the owner's chat message or listed comment, or it is a
    record entry that cites one. The collector's own word for it never counts.

    `text` is the entry's snapshot; `row` is the record entry that holds the quote."""
    origin = origins.get(str(entry.get("origin_ref")))
    if origin is None:
        return False
    ref, source = origin["ref"], str(entry["source"])
    if row is not None:
        if origin["kind"] == "chat":
            return lg.holds(row, ref)
        # a web address writes the id right after `issuecomment-`
        return bool(re.search(rf"(?<![A-Za-z0-9]){re.escape(ref)}(?![A-Za-z0-9])", row))
    if origin["kind"] == "chat":
        if source != f"chat:{ref}":
            return False
    else:
        of_comment = source == f"comment:{ref}" or (
            source.startswith(FORK_URL) and source.endswith(f"#issuecomment-{ref}")
        )
        if not of_comment or str(entry["location"].get("comment")) != ref:
            return False
        if origin["text"] is None:  # read once, and only when a label needs it
            origin["text"] = comment_body(ref)
    message = findings.flat(origin["text"])  # the snapshot is the message itself
    return bool(message) and findings.flat(text) == message


def _record_entry(
    entry: dict[str, Any], record: Path, words: dict[str, str]
) -> str | None:
    """The one entry of the record at the cited lines that holds the quotation and whose own
    state is the claimed state word."""
    try:
        raw = record.read_bytes()
    except OSError:
        return None
    if entry["digest"] != sha256_hex(raw):
        return None  # the cited lines must be the record's own
    first, last = entry["location"]["lines"]
    found = [
        (text, state)
        for start, end, text, state in lg.record_entries(
            raw.decode("utf-8", errors="replace"), words
        )
        if start <= last and end >= first and lg.holds(text, entry["quotation"])
    ]
    word = str(entry.get("state_word") or "")
    if len(found) != 1 or not lg.leads(found[0][1], word):
        return None
    text, state = found[0]
    longer = (w for w in words if len(w) > len(word) and words[w] != words.get(word))
    return None if any(lg.leads(state, w) for w in longer) else text


def _snapshot(entry: dict[str, Any], run_dir: Path) -> tuple[str | None, str]:
    """`(why the quotation does not stand, the snapshot's text)`."""
    folder = run_dir / SNAPSHOTS
    path = run_dir / str(entry["snapshot"])
    if folder.is_symlink() or path.is_symlink():
        return "the snapshot is a symbolic link", ""
    if not path.resolve().is_relative_to(folder.resolve()):
        return "the snapshot is outside the snapshots folder", ""
    try:
        raw = path.read_bytes()
    except OSError:
        return "the snapshot cannot be read", ""
    if entry["digest"] != sha256_hex(raw):
        return "the snapshot changed since it was saved", ""
    text = raw.decode("utf-8", errors="replace")
    lines = text.splitlines()
    span = entry["location"].get("lines")
    if not (
        isinstance(span, list)
        and len(span) == 2
        and all(type(n) is int for n in span)
        and 1 <= span[0] <= span[1] <= len(lines)
    ):
        return "the cited lines are not in the snapshot", ""
    cited = "\n".join(lines[span[0] - 1 : span[1]])
    if not lg.holds(cited, entry["quotation"]):
        return "the quotation is not in the cited lines", ""
    return None, text


def problem(
    entry: Any,
    run_dir: Path,
    root: Path,
    named: list[str],
    origins: dict[str, dict],
    maps: dict[Path, dict[str, str]],
) -> str | None:
    """Why an entry is dropped; None when it is kept."""
    if not isinstance(entry, dict):
        return "not an entry"
    missing = [k for k in REQUIRED if entry.get(k) in (None, "")]
    if missing:
        return "missing " + ", ".join(missing)
    unknown = sorted(set(entry) - set(REQUIRED) - set(OPTIONAL))
    if unknown:
        return "unknown field " + ", ".join(unknown)
    if not (isinstance(entry["quotation"], str) and entry["quotation"].strip()):
        return "no quotation"
    if not isinstance(entry["location"], dict):
        return "no location"
    if any(CONCLUSION.search(str(entry.get(k) or "")) for k in FREE_TEXT):
        return "states a conclusion outside the quotation"
    if not allowed_source(str(entry["source"]), root, named, origins):
        return "the source is outside what the run may read"
    label = entry["label"]
    if label not in lg.LABELS or label == "Inference":
        return f"{label!r} is not a label of a quotation"
    stands_not, text = _snapshot(entry, run_dir)
    if stands_not:
        return stands_not
    row = None
    if entry.get("record") or entry.get("state_word"):
        record = lg.in_folder(run_dir, str(entry.get("record")))
        mapped = lg.label_of(maps, record, str(entry.get("state_word")))
        if label not in (mapped, lg.UNVERIFIED):
            return f"labelled {label}, but the record's legend gives {mapped}"
        if lg.in_folder(run_dir, str(entry["source"])) != record:
            return "the source is not the named record"
        if label != lg.UNVERIFIED:
            row = _record_entry(entry, record, maps.get(record, {}))
            if row is None:
                return "not a quotation of a row of the named record with that state"
    if label in lg.OWNER_LABELS and not owner_route(entry, origins, text, row):
        return f"{label} without an owner-origin route"
    return None


def check(run_dir: Path, request: dict[str, Any], data: Any) -> tuple[dict, list[str]]:
    """`(evidence file with the dropped entries moved aside, named sources not covered)`."""
    if not isinstance(data, dict) or not isinstance(data.get("entries"), list):
        raise lg.BadInput(f"{EVIDENCE_FILE} has no `entries` list")
    lists = [data.get("searched"), data.get("dropped")]
    lists += [request.get(k) for k in ("sources", "records", "owner_origin")]
    lists += [d.get("source_refs") for d in request.get("decisions") or []]
    if any(value is not None and not isinstance(value, list) for value in lists):
        raise lg.BadInput("searched, dropped, sources, records and the like are lists")
    if not all(isinstance(row, dict) for row in data.get("dropped") or []):
        raise lg.BadInput("every `dropped` row is an object")
    root = Path((request.get("origin") or {}).get("worktree") or Path.cwd()).resolve()
    named = named_sources(request)
    origins = {  # a comment id may arrive as a JSON number; its text is read from GitHub
        str(o["ref"]): {
            "kind": o["kind"],
            "ref": str(o["ref"]),
            "text": str(o.get("text") or "") if o["kind"] == "chat" else None,
        }
        for o in request.get("owner_origin") or []
        if isinstance(o, dict) and o.get("ref") and o.get("kind") in ("chat", "comment")
    }
    map_file = run_dir / lg.MAP_FILE
    maps = (
        lg.check_legend(lg.read_json(map_file), run_dir)[0] if map_file.exists() else {}
    )
    kept: list[dict[str, Any]] = []
    dropped = list(data.get("dropped") or [])
    for entry in data["entries"]:
        reason = problem(entry, run_dir, root, named, origins, maps)
        if reason is None:
            kept.append(entry)
        else:
            name = entry.get("id") if isinstance(entry, dict) else None
            dropped.append({"id": name, "reason": reason})
    searched = [
        s
        for s in data.get("searched") or []
        if isinstance(s, dict)
        and str(s.get("note") or "").strip()
        and not CONCLUSION.search(str(s["note"]))
    ]
    seen = [str(e["source"]) for e in kept] + [str(s.get("source")) for s in searched]
    uncovered = [n for n in named if not any(same_source(n, s) for s in seen)]
    return {**data, "entries": kept, "dropped": dropped}, uncovered


def evidence_main(args: list[str]) -> None:
    parser = argparse.ArgumentParser(
        prog="superclaude review decide evidence", allow_abbrev=False
    )
    parser.add_argument("--dir", type=Path, required=True, help="the run folder")
    parser.add_argument("--request", type=Path, required=True)
    ns = parser.parse_args(args)
    path = ns.dir / EVIDENCE_FILE
    try:
        if path.is_symlink():
            raise lg.BadInput(f"refusing to use a symlink: {path}")
        request = lg.read_json(ns.request)
        problems = contract.validate_request(request)
        if problems:
            raise lg.BadInput("the request is not valid: " + "; ".join(problems))
        given = lg.read_json(path)
        data, uncovered = check(ns.dir, request, given)
    except lg.BadInput as exc:
        print(exc, file=sys.stderr)
        sys.exit(2)
    except FetchFailed as exc:  # a network fault never drops an entry for good
        print(exc, file=sys.stderr)
        sys.exit(1)
    contract.write_atomic(path, json.dumps(data, indent=2) + "\n")
    for row in data["dropped"]:
        print(f"dropped {row.get('id')}: {row.get('reason')}", file=sys.stderr)
    for name in uncovered:
        print(f"no quotation and no searched line for {name}", file=sys.stderr)
    print(json.dumps({"kept": len(data["entries"]), "dropped": len(data["dropped"])}))
    # the `dropped` list is a log: only a drop of this run asks for a repair
    fresh = len(data["dropped"]) > len(given.get("dropped") or [])
    sys.exit(1 if uncovered else 20 if fresh else 0)
