"""Offline recount of recorded review panel runs: no model call, no subprocess, no network.

A run is a folder holding ``panel/precheck.json``. Its files are that file, ``artifacts/input-snapshot.yaml`` when
present, and ``panel/cards/*.md``. They are listed with their sha256 first, and the figures are counted only from a
list whose every file still matches.
"""

from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path

import click
import yaml

from superclaude.cli.review import card_convert
from superclaude.cli.review import findings as fnd
from superclaude.cli.review import findings_v2 as fv2
from superclaude.cli.review.handoff.engine import project_v1

INPUTS_SCHEMA = "review-replay-inputs/1"
SCHEMA = "review-replay/1"
PRECHECK = "panel/precheck.json"
SNAPSHOT = "artifacts/input-snapshot.yaml"
CARDS = "panel/cards/"


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _read(path: Path) -> bytes:
    try:
        return path.read_bytes()
    except OSError as exc:
        raise click.ClickException(f"cannot read {path}: {exc}") from exc


def _json(data: bytes, path: Path):
    try:
        return json.loads(data)
    except (ValueError, RecursionError) as exc:
        raise click.ClickException(f"{path} is not valid JSON: {exc}") from exc


def build_inputs(root: Path) -> str:
    """The input list of every run under root, one file entry per line, sorted by path."""
    found: list[Path] = []
    for precheck in root.rglob("precheck.json"):
        if precheck.parent.name != "panel":
            continue
        run = precheck.parent.parent
        found.append(precheck)
        found.extend((run / CARDS).glob("*.md"))
        if (run / SNAPSHOT).exists():
            found.append(run / SNAPSHOT)
    base = root.resolve()
    for path in found:
        if base not in path.resolve().parents:
            raise click.ClickException(f"{path} is a link that leaves --root")
    entries = sorted(
        (p.relative_to(root).as_posix(), _sha(_read(p))) for p in set(found)
    )
    lines = ",\n".join(
        json.dumps({"path": path, "sha256": sha}, sort_keys=True)
        for path, sha in entries
    )
    return f'{{"schema": "{INPUTS_SCHEMA}", "files": [\n{lines}\n]}}\n'


def _load(root: Path, inputs: Path) -> dict[str, dict]:
    """{run folder: {"precheck": bytes, "snapshot": Path | None, ...}} of a list whose files all match."""
    listed = _json(_read(inputs), inputs)
    if (
        not isinstance(listed, dict)
        or listed.get("schema") != INPUTS_SCHEMA
        or not isinstance(listed.get("files"), list)
    ):
        raise click.ClickException(f"{inputs} is not a {INPUTS_SCHEMA} list")
    base = root.resolve()
    files: dict[str, tuple[Path, bytes]] = {}
    for entry in listed["files"]:
        if not (isinstance(entry, dict) and isinstance(entry.get("path"), str)):
            raise click.ClickException(f"{inputs} has a file entry without a path")
        name = entry["path"]
        try:
            target = (base / name).resolve()
        except (OSError, ValueError) as exc:
            raise click.ClickException(f"cannot read {name!r}: {exc}") from exc
        # An absolute listed path would end up in the output as a run name.
        if Path(name).is_absolute() or base not in target.parents:
            raise click.ClickException(f"listed path is outside --root: {name}")
        data = _read(target)
        if _sha(data) != entry.get("sha256"):
            raise click.ClickException(f"hash changed: {name}")
        files[name] = (target, data)

    runs: dict[str, dict] = {}
    for name, (target, data) in files.items():
        if f"/{name}".endswith(f"/{PRECHECK}"):
            runs[name[: -len(PRECHECK)]] = {
                "precheck": (target, data),
                "snapshot": None,
                "cards": [],
            }
    for name, (target, data) in sorted(files.items()):
        if f"/{name}".endswith(f"/{PRECHECK}"):
            continue
        prefix, is_card, card = name.rpartition(CARDS)
        if is_card and "/" not in card and prefix in runs:
            runs[prefix]["cards"].append((target, data))
        elif name.endswith(SNAPSHOT) and name[: -len(SNAPSHOT)] in runs:
            runs[name[: -len(SNAPSHOT)]]["snapshot"] = (target, data)
        else:
            raise click.ClickException(f"listed file belongs to no run: {name}")
    return runs


def _spelling(path: str) -> str:
    path = path.replace("\\", "/")
    while path.startswith("./"):
        path = path[2:]
    return path


def _snapshot_names(snapshot: tuple[Path, bytes]) -> set[str]:
    """The file names of the snapshot bytes the hash was checked on."""
    path, data = snapshot
    try:
        doc = yaml.safe_load(data)
    except (yaml.YAMLError, ValueError, RecursionError) as exc:
        raise click.ClickException(f"{path} is not valid YAML: {exc}") from exc
    scopes = [doc, doc.get("input_snapshot")] if isinstance(doc, dict) else []
    listed = any(
        isinstance(s, dict) and isinstance(s.get(key), list)
        for s in scopes
        for key in ("file_list", "files")
    )
    names: set[str] = set()
    entries = card_convert.snapshot_entries(doc)
    for entry in entries:
        name = entry.get("path") if isinstance(entry, dict) else entry
        if isinstance(name, str):
            names.add(_spelling(name))
    # An empty list is a real snapshot of no files; no list, or one naming none, is not.
    if not listed or (entries and not names):
        raise click.ClickException(f"{path} has no file list")
    return names


def _citations(precheck: tuple[Path, bytes], snapshot: tuple[Path, bytes] | None):
    path, data = precheck
    doc = _json(data, path)
    rows = doc.get("citations") if isinstance(doc, dict) else None
    if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
        raise click.ClickException(f"{path} has no citations list")
    known = _snapshot_names(snapshot) if snapshot else set()
    count: Counter = Counter(checked=len(rows))
    for row in rows:
        if not row.get("flag"):
            continue
        reason = str(row.get("reason"))
        count.update(["flagged", f"by_flag/{row['flag']}", f"by_reason/{reason}"])
        if reason != "not-in-snapshot":
            continue
        cited = _spelling(str(row.get("path")))
        matches = sum(
            s == cited or s.endswith(f"/{cited}") or cited.endswith(f"/{s}")
            for s in known
        )
        if matches:
            count["other_spelling" if matches == 1 else "ambiguous_spelling"] += 1
    return count


def _citation_figures(count: Counter) -> dict:
    out: dict = {
        key: count[key]
        for key in ("checked", "flagged", "other_spelling", "ambiguous_spelling")
    }
    for group in ("by_flag", "by_reason"):
        out[group] = {
            key.split("/", 1)[1]: n
            for key, n in count.items()
            if key.startswith(f"{group}/")
        }
    return out


def _coverage_rows(text: str) -> list[str]:
    """The coverage rows the card's own findings-v2 block names."""
    # Looked up at call time: pull request 2100 makes both names public, and a
    # top-level import of either form would stop every command before or after it.
    blocks_after = getattr(fnd, "blocks_after", None) or getattr(fnd, "_blocks_after")
    heading = getattr(fnd, "FINDINGS_HEADING", None) or getattr(fnd, "_HEAD_FINDINGS")
    _, blocks = blocks_after(text, heading, fv2.INFO)
    rows: list[str] = []
    for _, line in blocks[-1][1] if blocks else []:
        try:
            named = json.loads(line).get("coverage_rows")
        except (ValueError, AttributeError):
            continue
        if isinstance(named, list):
            rows += [r for r in named if isinstance(r, str)]
    return rows


def _card(data: bytes) -> Counter:
    text = data.decode("utf-8", errors="replace")
    rows = ["-", *_coverage_rows(text)]
    block = fv2.parse_block(text, assigned_rows=rows, observed_rows=rows)
    count: Counter = Counter(total=1, invalid=0 if block["ok"] else 1)
    if project_v1(text) is not None:
        count["accepted"] += 1
        count["accepted_with_findings"] += bool(block["findings"])
    for finding in block["findings"] if block["ok"] else []:
        paths = {c.get("path") for c in finding.get("citations") or []}
        count["findings"] += 1
        count["blocking"] += bool(finding["blocking"])
        count["anchored"] += finding.get("anchor") is not None
        count["multi_file"] += len(paths) >= 2
        count["blocking_single_file"] += bool(finding["blocking"]) and len(paths) == 1
    return count


def _card_figures(cards: dict[str, Counter]) -> dict:
    count: Counter = sum(cards.values(), Counter())
    return {
        "cards": {"total": count["total"], "invalid": count["invalid"]},
        "findings": {
            "total": count["findings"],
            **{
                key: count[key]
                for key in (
                    "blocking",
                    "anchored",
                    "multi_file",
                    "blocking_single_file",
                )
            },
        },
        "bridge": {key: count[key] for key in ("accepted", "accepted_with_findings")},
    }


def replay(root: Path, inputs: Path) -> dict:
    """The review-replay/1 figures of the listed runs."""
    seen: set[tuple] = set()
    totals: Counter = Counter()
    cards: dict[str, Counter] = {}
    per_run: dict[str, dict] = {}
    duplicates = no_snapshot = 0
    loaded = _load(root, inputs)
    for prefix in sorted(loaded, key=lambda p: p.rstrip("/")):
        run = loaded[prefix]
        snapshot = run["snapshot"]
        key = (
            _sha(run["precheck"][1]),
            snapshot and _sha(snapshot[1]),
            tuple(sorted(_sha(data) for _, data in run["cards"])),
        )
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        no_snapshot += snapshot is None
        citations = _citations(run["precheck"], snapshot)
        totals.update(citations)
        own = {_sha(data): _card(data) for _, data in run["cards"]}
        cards.update(own)
        figures = _card_figures(own)
        del figures["bridge"]
        per_run[prefix.rstrip("/") or "."] = {
            "citations": _citation_figures(citations),
            **figures,
        }
    return {
        "schema": SCHEMA,
        "runs": len(per_run),
        "duplicate_runs": duplicates,
        "no_snapshot": no_snapshot,
        "citations": _citation_figures(totals),
        **_card_figures(cards),
        "per_run": per_run,
    }
