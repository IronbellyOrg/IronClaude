"""One review round of /sc:handoff on the review engine (design section 5.5, DD-1, DD-3, DD-4).

``panel.resolve`` and the manifest functions are called as library functions;
``verify-citations``, ``cluster``, ``merge`` and ``ledger revise`` run as
``superclaude review`` subprocesses (argv list, no shell). Nothing here calls a model,
and nothing here changes the run state: the caller records the round and moves the run.
The engine folder of round n is ``<run>/rounds/round-<n>/``; the ledger is
``<run>/ledger.json``, shared by both rounds.
"""

from __future__ import annotations

import functools
import json
import re
import shutil
import subprocess
import sys
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from superclaude.cli.review import findings as fnd
from superclaude.cli.review import findings_v2 as fv2
from superclaude.cli.review import manifest as mf
from superclaude.cli.review import panel
from superclaude.cli.review.handoff.accept import SCHEMA_ID as SUMMARY_SCHEMA
from superclaude.cli.review.handoff.intake import FROZEN_FILE
from superclaude.cli.review.handoff.roles import RUN_TIERS_FILE, Roles
from superclaude.cli.review.handoff.runstate import (
    RUN_SCHEMA,
    RunState,
    atomic_write,
    load,
)
from superclaude.cli.review.handoff.safety import redact_text

LABEL = "engine"
TEMPLATE = "@handoff-review"
BRIEF = "reviewer-brief"
LEDGER_FILE = "ledger.json"
RETURN_FILE = "return-contract.yaml"
RETURN_SCHEMA = "handoff-round-return/1"
LENSES = {"ra-1": "support", "rb-1": "coverage", "rb-2": "operations"}
SEATS = len(LENSES)
LENSES["rb-3"] = "support"  # seated only by a 4-model eval arm
MIN_COMPLETE = 2
_READ_RANGE = re.compile(r"\bL(\d+)-(\d+)\b")
# the run of ranges written after the file name
_FROZEN_RANGES = re.compile(
    r"\bfrozen\.jsonl`?((?:(?:\s|[,;:&]|\band\b)*\bL\d+-\d+\b)+)"
)


class EngineError(Exception):
    """A round cannot go on: a missing input, a bad exclusion or a failed engine verb."""


@dataclass(frozen=True)
class EngineRun:
    """What a round needs of one run; ``runner`` is ``subprocess.run`` outside tests."""

    folder: Path
    roles: Roles
    runner: Callable[..., Any] = subprocess.run


@dataclass(frozen=True)
class RoundInfo:
    """An opened round. With ``degraded`` set, ``reviewers`` is empty: dispatch nothing."""

    n: int
    folder: Path
    reviewers: list[dict[str, Any]]  # reviewer_id, model, lens, fallbacks
    excluded: list[str]
    degraded: list[dict[str, Any]]  # slot_id, reason


def round_dir(run: EngineRun, n: int) -> Path:
    return Path(run.folder) / "rounds" / f"round-{n}"


def _json(body: Any) -> str:
    return json.dumps(body, indent=2, ensure_ascii=False) + "\n"


def _resolution(folder: Path) -> dict[str, Any]:
    try:
        return json.loads(
            (folder / "panel" / "resolution.json").read_text(encoding="utf-8")
        )
    except (OSError, ValueError) as exc:
        raise EngineError(f"{folder.name} is not open") from exc


# ---- exclusion ------------------------------------------------------------------


def guard_exclusion(roles: Roles, ids: list[str]) -> None:
    """``hard_exclude`` holds model ids only; a class word would exclude nothing."""
    unknown = sorted(set(ids) - set(roles.models))
    if unknown:
        raise EngineError(f"not model ids of the roles file: {', '.join(unknown)}")


def _exclusion(roles: Roles, state: RunState, n: int) -> list[str]:
    """Every model of the class of each assembler model that wrote draft 1 to n (PQ-1)."""
    drafts = {f"draft-{i}" for i in range(1, n + 1)}
    writers = [
        a
        for a in state.attempts
        if a["role"] == "assembler"
        and a["subject"] in drafts
        and a["completion"] == "complete"
    ]
    if drafts - {a["subject"] for a in writers}:
        raise EngineError("no accepted assembler attempt for a reviewed draft")
    guard_exclusion(roles, [a["requested_model"] for a in writers])
    classes = {roles.models[a["requested_model"]]["class"] for a in writers}
    return sorted(m for m, e in roles.models.items() if e["class"] in classes)


# ---- open -----------------------------------------------------------------------


def _snapshot(run: EngineRun, folder: Path, n: int) -> tuple[str, str]:
    """Write the input snapshot; ``(its sha256, input_tree_sha256)``."""
    files = [
        {"path": name, "sha256": mf.sha256_file(Path(run.folder) / name)}
        for name in (FROZEN_FILE, f"draft-{n}.md")
    ]
    tree = mf.sha256_json(files)
    path = folder / "artifacts" / "input-snapshot.yaml"  # JSON is valid YAML
    atomic_write(path, _json({"file_list": files, "input_tree_sha256": tree}))
    return mf.sha256_file(path), tree


def _resolve(
    run: EngineRun, state: RunState, n: int, excluded: list[str]
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """``(resolution, degraded slots)`` of round n."""
    template = panel.load_panel(TEMPLATE)
    kind = "first" if n == 1 else "re-review"
    try:
        out = panel.resolve(
            template,
            panel.load_tiers(str(Path(run.folder) / RUN_TIERS_FILE)),
            env="gateway",
            run_id=state.run_id,
            review_kind=kind,
            hard_exclude=excluded,
            strict_distinct=True,
        )
    except panel.ExclusionExhausted as exc:
        slot = next(
            (s["slot_id"] for s in template["slots"] if s["tier"] == exc.tier), None
        )
        degraded = [{"slot_id": slot, "reason": str(exc)}]
        return {
            "schema": panel.RESOLUTION_SCHEMA,
            "run_id": state.run_id,
            "review_kind": kind,
            "reviewers": [],
            "excluded": {"models": excluded},
        }, degraded
    degraded = list(out["skipped_slots"])
    if not degraded and len(out["reviewers"]) < SEATS:
        reason = f"{len(out['reviewers'])} reviewers resolved, {SEATS} needed"
        degraded = [{"slot_id": None, "reason": reason}]
    return out, degraded


def _change(before: dict[str, Any], after: dict[str, Any]) -> dict[str, Any]:
    """What round 2 resolved differently from round 1; empty when nothing."""
    old = {r["reviewer_id"]: r["model"] for r in before["reviewers"]}
    new = {r["reviewer_id"]: r["model"] for r in after["reviewers"]}
    added = sorted(set(after["excluded"]["models"]) - set(before["excluded"]["models"]))
    moved = {
        rid: [old.get(rid), new.get(rid)]
        for rid in sorted(set(old) | set(new))
        if old.get(rid) != new.get(rid)
    }
    return {"added_exclusions": added, "reviewers": moved} if added or moved else {}


def open_round(
    run: EngineRun, n: int, *, arm: dict[str, Any] | None = None
) -> RoundInfo:
    """Snapshot, resolve the panel and freeze the manifest of round n (1 or 2).

    ``arm`` (eval only) is a ready resolution: its seats are the ones under test, so
    the panel is not resolved and no model is excluded.
    """
    if n not in (1, 2):
        raise EngineError("the round is 1 or 2")
    folder = round_dir(run, n)
    if (folder / "panel" / "resolution.json").exists():
        raise EngineError(f"round {n} is already open")
    state = load(run.folder)
    brief = state.briefs.get(f"{BRIEF}.md") or state.briefs.get(BRIEF)
    if not brief or not (Path(run.folder) / f"draft-{n}.md").is_file():
        raise EngineError("the reviewed draft or the reviewer brief hash is missing")
    excluded = [] if arm else _exclusion(run.roles, state, n)
    guard_exclusion(run.roles, excluded)
    for sub in ("panel/cards", "artifacts", "merge-in"):
        (folder / sub).mkdir(parents=True, exist_ok=True)
    snapshot_sha, tree = _snapshot(run, folder, n)
    resolution, degraded = (dict(arm), []) if arm else _resolve(run, state, n, excluded)
    if n == 2:
        change = _change(_resolution(round_dir(run, 1)), resolution)
        if change:
            resolution["change_from_round_1"] = change
    if degraded:
        resolution["degraded"] = degraded
        atomic_write(folder / "panel" / "resolution.json", _json(resolution))
        return RoundInfo(n, folder, [], excluded, degraded)

    manifest = mf.new_manifest(
        run_id=f"{state.run_id}-r{n}",
        frozen={
            "snapshot_ref": "artifacts/input-snapshot.yaml",
            "snapshot_sha256": snapshot_sha,
            "input_tree_sha256": tree,
            "template_sha256": resolution["template_sha256"],
            "tiers_sha256": resolution["tiers_sha256"],
            "brief_template_sha256": brief,
            "schema_ids": [fv2.INFO, "findings-v1", RUN_SCHEMA, SUMMARY_SCHEMA],
        },
        engine_requested="panel",
        engine_effective="panel",
    )
    seats = len(resolution["reviewers"])
    mf.advance_stage(
        manifest,
        "resolved",
        {"reviewers_requested": seats, "reviewers_resolved": seats},
    )
    atomic_write(folder / "panel" / "resolution.json", _json(resolution))
    mf.save(folder / "panel" / "manifest.json", manifest)
    reviewers = [
        {
            "reviewer_id": r["reviewer_id"],
            "model": r["model"],
            "lens": LENSES[r["reviewer_id"]],
            "fallbacks": r["fallbacks"],
        }
        for r in resolution["reviewers"]
    ]
    return RoundInfo(n, folder, reviewers, excluded, [])


# ---- replies --------------------------------------------------------------------


def project_v1(reply_text: str) -> str | None:
    """The reply with its findings-v2 fence renamed to findings-v1, or None when invalid.

    A clean review (a closed, empty block) is valid. A line may carry only the
    findings-v1 keys and ``citations``; a blocking finding needs an ``anchor`` (PQ-2).
    """
    # The dummy coverage row waives only the empty-block rule; a line that names it is
    # still rejected, because ``coverage_rows`` is not an allowed key.
    parsed = fv2.parse_block(reply_text, assigned_rows=["-"], observed_rows=["-"])
    if not parsed["ok"]:
        return None
    allowed = {*fv2.V1_FIELDS, "citations"}
    for finding in parsed["findings"]:
        if not set(finding) <= allowed:
            return None
        if finding["blocking"] and finding.get("anchor") is None:
            return None
    _, blocks = fnd.blocks_after(reply_text, fnd.FINDINGS_HEADING, fv2.INFO)
    at = blocks[-1][0] - 1
    lines = reply_text.splitlines(keepends=True)
    lines[at] = lines[at].replace(fv2.INFO, "findings-v1", 1)
    out = "".join(lines)
    return out if fnd.parse_block(out)["ok"] else None


def _says_what_it_read(reply_text: str, frozen_lines: int) -> bool:
    """A ``Read:`` line outside the block names a range of ``frozen.jsonl`` (F5).

    The ranges must follow the file name, as in ``Read: frozen.jsonl L1-40, L90-95``:
    a range of the draft or of another file does not count.
    """
    _, blocks = fnd.blocks_after(reply_text, fnd.FINDINGS_HEADING, fv2.INFO)
    start, body, _closed = blocks[-1]
    lines = reply_text.splitlines()
    outside = lines[: start - 1] + lines[start + len(body) + 1 :]
    return any(
        1 <= int(a) <= int(b) <= frozen_lines
        for line in outside
        if line.startswith("Read:")
        for ranges in _FROZEN_RANGES.findall(line)
        for a, b in _READ_RANGE.findall(ranges)
    )


def record_reviewer(
    run: EngineRun, n: int, reviewer_id: str, completion: str, reply_text: str
) -> str:
    """Record one attempt of one reviewer and return the completion recorded.

    A ``complete`` reply that does not pass is recorded ``invalid``. A new attempt is
    allowed after one that did not complete.
    """
    folder = round_dir(run, n)
    ids = frozenset(r["reviewer_id"] for r in _resolution(folder)["reviewers"])
    path = folder / "panel" / "manifest.json"
    manifest = mf.load(path)
    if manifest["state"] == "resolved":
        mf.advance_stage(manifest, "dispatched")
    text = redact_text(reply_text or "", source_label=LABEL).text
    projected = None
    if completion == "complete":
        frozen = int(load(run.folder).source.get("frozen_lines") or 0)
        projected = project_v1(text)
        if projected is not None and not fnd.parse_block(projected)["findings"]:
            if not _says_what_it_read(text, frozen):
                projected = None
        if projected is None:
            completion = "invalid"
    attempt = 1 + sum(
        a["stage"] == "collected" and a["reviewer_id"] == reviewer_id
        for a in manifest["attempts"]
    )
    mf.record_attempt(
        manifest,
        "collected",
        reviewer_id,
        str(attempt),
        completion,
        allowed_ids=ids,
    )
    if projected is not None:
        atomic_write(folder / "panel" / "cards" / f"{reviewer_id}.md", text)
        atomic_write(folder / "merge-in" / f"{reviewer_id}.md", projected)
    mf.save(path, manifest)
    return completion


# ---- close ----------------------------------------------------------------------


@functools.cache
def _executable() -> tuple[str, ...]:
    found = shutil.which("superclaude")
    return (found,) if found else (sys.executable, "-m", "superclaude.cli.main")


def _cli(run: EngineRun, *args: str) -> str:
    done = run.runner([*_executable(), "review", *args], capture_output=True, text=True)
    if done.returncode != 0:
        why = redact_text(done.stderr or "", source_label=LABEL).text
        raise EngineError(f"review {args[0]} exited {done.returncode}: {why}")
    return done.stdout


def _verdict(
    n: int,
    decision: str,
    rows: list[dict[str, Any]],
    blocking_ids: list[str],
    reasons: list[str],
) -> dict[str, Any]:
    done = [r for r in rows if r["completion"] == "complete"]
    return {
        "round": n,
        "decision": decision,
        "blocking_ids": blocking_ids,
        "reviewers_complete": len(done),
        "lenses_complete": [r["lens"] for r in done],
        "reviewers": rows,
        "reasons": reasons,
    }


def _rows(resolution: dict[str, Any], manifest: dict[str, Any]) -> list[dict[str, Any]]:
    latest = {
        a["reviewer_id"]: a["completion"]
        for a in manifest["attempts"]
        if a["stage"] == "collected"
    }
    return [
        {
            "reviewer_id": r["reviewer_id"],
            "requested_model": r["model"],
            "lens": LENSES[r["reviewer_id"]],
            "completion": latest.get(r["reviewer_id"]),
        }
        for r in resolution["reviewers"]
    ]


def close_round(run: EngineRun, n: int) -> dict[str, Any]:
    """Verify, cluster and merge the replies of round n, publish the round, return the verdict.

    Fewer than 2 complete reviewers is DEGRADED and starts no subprocess. Otherwise
    every reviewer needs a recorded attempt (``manifest.Invalid`` without one).

    shortcut: a crash between ``merge`` and ``published`` cannot be replayed, because
    the ledger refuses a round twice; delete the run and start again, or add a ledger
    check here if that happens in practice.
    """
    folder = round_dir(run, n)
    resolution = _resolution(folder)
    if resolution.get("degraded"):
        reasons = [f"{d['slot_id']}: {d['reason']}" for d in resolution["degraded"]]
        return _verdict(n, "DEGRADED", [], [], reasons)
    path = folder / "panel" / "manifest.json"
    manifest = mf.load(path)
    if manifest["state"] == "published":
        return json.loads((folder / RETURN_FILE).read_text(encoding="utf-8"))["verdict"]
    rows = _rows(resolution, manifest)
    done = [r["reviewer_id"] for r in rows if r["completion"] == "complete"]
    if len(done) < MIN_COMPLETE:
        return _verdict(n, "DEGRADED", rows, [], ["too_few_reviewers"])

    ids = frozenset(r["reviewer_id"] for r in rows)
    mf.advance_stage(manifest, "collected", expected_ids=ids)
    mf.advance_stage(manifest, "calibrated", {"method": "not_used"})
    mf.save(path, manifest)
    cards = str(folder / "panel" / "cards")
    snapshot = str(folder / "artifacts" / "input-snapshot.yaml")
    _cli(
        run,
        "verify-citations",
        "--cards",
        cards,
        "--snapshot",
        snapshot,
        "--root",
        str(run.folder),
        "--out",
        str(folder),
    )
    _cli(run, "cluster", cards, "--snapshot", snapshot, "--out", str(folder))
    mf.advance_stage(manifest, "clustered")
    mf.save(path, manifest)

    report = folder / "merged-report.md"
    reports = [
        arg
        for rid in done
        for arg in ("--report", f"{rid}={folder / 'merge-in' / f'{rid}.md'}")
    ]
    merged = json.loads(
        _cli(
            run,
            "merge",
            "--ledger",
            str(Path(run.folder) / LEDGER_FILE),
            "--doc",
            str(Path(run.folder) / f"draft-{n}.md"),
            "--round",
            str(n),
            *reports,
            "--resolution",
            str(folder / "panel" / "resolution.json"),
            "--out",
            str(report),
            "--cap",
            "2",
        )
    )
    mf.advance_stage(manifest, "debated", {"method": "deterministic_findings_merge"})
    mf.advance_stage(manifest, "validated")
    mf.save(path, manifest)

    verdict = _verdict(n, merged["decision"], rows, merged["brief_ids"], [])
    audit = [
        f"round {n} of run {manifest['run_id']}",
        f"excluded {' '.join(resolution['excluded']['models'])}",
        *(
            f"{r['reviewer_id']} {r['requested_model']} {r['lens']} {r['completion']}"
            for r in rows
        ),
        f"merge {merged['decision']} blocking {' '.join(merged['brief_ids']) or 'none'}",
    ]
    mf.publish_files(
        folder,
        {
            "REPORT.md": report.read_bytes(),
            RETURN_FILE: _json({"schema": RETURN_SCHEMA, "verdict": verdict}).encode(),
            "audit.log": ("\n".join(audit) + "\n").encode(),
        },
        path,
    )
    return verdict


def revise_ledger(run: EngineRun) -> dict[str, Any]:
    """Apply ``draft-2.md`` and its fix map to the ledger; returns what the verb printed.

    Call it once: a second call would shift the ledger's spans again.
    """
    folder = Path(run.folder)
    return json.loads(
        _cli(
            run,
            "ledger",
            "revise",
            "--ledger",
            str(folder / LEDGER_FILE),
            "--old",
            str(folder / "draft-1.md"),
            "--new",
            str(folder / "draft-2.md"),
            "--fixmap",
            str(folder / "fixmap-2.md"),
        )
    )
