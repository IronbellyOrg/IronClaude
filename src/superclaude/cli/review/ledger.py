"""Typed finding ledger (review-ledger/1): rows, statuses and the verdict.

Only this module changes a finding's status; a reviewer's own prior lines are
recorded as notes and never change one. Deterministic, standard library only.

A ledger may carry an optional top-level `digest` field,
{"source": "stoprule-ledger", "sha256": <sha256 of the report's stoprule-ledger fence text, non-blank
lines joined with newlines>}: it identifies the stoprule report that `from_stoprule` mapped into the ledger
(the report, not the ledger after a later `defer` or `merge_round`). A ledger without it still loads.
"""

from __future__ import annotations

import hashlib
import json
import os
import random
import re
import tempfile
from typing import Any, Callable, Collection, Mapping, Sequence

from superclaude.cli.review import findings as fnd

SCHEMA = "review-ledger/1"
SCHEMA_FILES = "review-ledger/2"  # several files; see ledger_files
CAPTURE_SCHEMA = "review-capture/1"
STATUSES = ("open", "resolved_check", "resolved", "regressed", "deferred")
_SEV_RANK = {"MINOR": 0, "MAJOR": 1, "CRITICAL": 2}

REVISER_RULES = (
    "Rules for the reviser (restating the Review Loop's Reviser contract): revise only text a blocking finding names; "
    "add no rule, mechanism or section no blocking finding calls for; each added paragraph or table cites its finding id; "
    "prefer deleting or narrowing to adding; report the byte size before and after, with the bytes added and deleted per finding id."
)


class LedgerError(Exception):
    """A ledger operation was refused (wrong round, unknown row, unreadable file)."""


class StopruleMapError(LedgerError):
    """A stoprule report cannot be mapped into review-ledger/1; the message starts with the case name."""


# Final status of a stoprule claim or frozen prior -> (ledger status, blocking). stoprule's own statuses
# `unconfirmed` and `pending` have no ledger status: from_stoprule refuses them.
STOPRULE_STATUS_MAP = {
    "confirmed": ("open", True),
    "confirmed-audit": ("open", True),
    "unresolved-prior": ("open", True),
    "minor": ("open", False),
    "minor-form": ("open", False),
    "late-found": ("open", False),
    "resolved": ("resolved", False),
}
_STOPRULE_FENCE_OPEN = "```stoprule-ledger"
_STOPRULE_SENTINEL = re.compile(r"^<!-- stoprule v1 (.*) -->$")
_STOPRULE_REVIEWER_KINDS = ("claim", "prior", "checked")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def new_ledger(doc: str | None, cap: int = 4) -> dict:
    """A review-ledger/1 for one document, or a review-ledger/2 when doc is None."""
    schema = SCHEMA_FILES if doc is None else SCHEMA
    return {"schema": schema, "doc": doc, "cap_reviews": cap, "rounds": [], "rows": []}


def load(path: str) -> dict:
    try:
        with open(path, encoding="utf-8") as fh:
            obj = json.load(fh)
    except (OSError, json.JSONDecodeError) as exc:
        raise LedgerError(f"cannot read ledger {path}: {exc}") from exc
    if not isinstance(obj, dict) or obj.get("schema") not in (SCHEMA, SCHEMA_FILES):
        raise LedgerError(f"{path} is not a {SCHEMA} file")
    return obj


def save(ledger: dict, path: str) -> None:
    """Write the ledger atomically (temp file in the same directory, then os.replace)."""
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".ledger-", suffix=".tmp", dir=directory)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(ledger, fh, indent=1, ensure_ascii=False)
            fh.write("\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def _row(ledger: dict, lid: str) -> dict:
    for r in ledger["rows"]:
        if r["lid"] == lid:
            return r
    raise LedgerError(f"unknown ledger id {lid}")


def _view(row: dict) -> dict:
    paths = {k: row[k] for k in ("path", "path2") if k in row}
    return {
        **paths,
        "fp": row["fp"],
        "span": row.get("span"),
        "span2": row.get("span2"),
        "refs_norm": row.get("refs", []),
    }


def _confidence(row: dict) -> str:
    per_round: dict[int, set[str]] = {}
    for m in row["members"]:
        per_round.setdefault(m["round"], set()).add(m["reviewer_id"])
    return "overlap" if any(len(v) >= 2 for v in per_round.values()) else "single"


def _decision(ledger: dict, verdict: str, n: int) -> str:
    if verdict == "PASS":
        return "PASS"
    return "REVISE" if n < ledger["cap_reviews"] else "ESCALATE"


def _brief_ids(ledger: dict) -> list[str]:
    return [
        r["lid"]
        for r in ledger["rows"]
        if r["blocking"] and r["status"] in ("open", "regressed")
    ]


def merge_round(
    ledger: dict,
    doc_text: str | Mapping[str, str],
    n: int,
    reviewers: Sequence[dict],
    expected_reviewers: Collection[str] | None = None,
) -> dict:
    """Merge the reports of round n into the ledger and compute the verdict and decision.

    doc_text: the document text (review-ledger/1), or {repo path: text} of every reviewed file (review-ledger/2).
    reviewers: dicts with reviewer_id, model, report_path and text, in resolution order.
    expected_reviewers: review-ledger/2 only; every one of them needs a report.
    Raises LedgerError, changing nothing, when no reviewer produced a valid findings block.
    review-ledger/1: a reviewer with an invalid block is skipped for clearing but its parsable findings are kept.
    review-ledger/2: the round is refused when any report is invalid or an expected one is missing.
    """
    if (ledger.get("digest") or {}).get("source") == "stoprule-ledger":
        raise LedgerError(
            "this ledger was imported from a stoprule report and does not take another round"
        )
    several = not isinstance(doc_text, str)
    if several != (ledger["schema"] == SCHEMA_FILES):
        raise LedgerError(
            f"a {ledger['schema']} ledger does not take this kind of round: "
            "one document goes to review-ledger/1, a file list to review-ledger/2"
        )
    if several:
        from superclaude.cli.review import ledger_files  # it imports this module
    expected = len(ledger["rounds"]) + 1
    if n != expected:
        raise LedgerError(
            f"round {n} cannot be merged: the ledger expects round {expected}"
        )
    if n > ledger["cap_reviews"]:
        raise LedgerError(
            f"round {n} cannot be merged: the review cap is {ledger['cap_reviews']} reviews"
            " and the loop has escalated"
        )
    ids = [r["reviewer_id"] for r in reviewers]
    if len(set(ids)) != len(ids):
        raise LedgerError("duplicate reviewer id in one round")
    warnings: list[str] = []
    block_ok: dict[str, bool] = {}
    entries: list[dict] = []
    all_findings: list[dict] = []
    priors: list[tuple[str, dict]] = []
    for rv in reviewers:
        parsed = fnd.parse_block(rv["text"])
        block_ok[rv["reviewer_id"]] = parsed["ok"]
        if not parsed["ok"]:
            msg = parsed["errors"][0]["msg"] if parsed["errors"] else "unknown error"
            warnings.append(
                f"{rv['reviewer_id']}: findings block problem ({len(parsed['errors'])} error(s)), first: {msg}"
            )
        for f in parsed["findings"]:
            a = ledger_files.bind(f, doc_text) if several else fnd.annotate(f, doc_text)
            a["_reviewer"] = rv["reviewer_id"]
            all_findings.append(a)
        for p in parsed["priors"]:
            priors.append((rv["reviewer_id"], p))
        entries.append(
            {
                "reviewer_id": rv["reviewer_id"],
                "model": rv.get("model"),
                "report": rv.get("report_path"),
                "report_sha256": sha256_text(rv["text"]),
                "block_ok": parsed["ok"],
            }
        )
    if not any(block_ok.values()):
        # No reviewer produced a valid findings block (a report that is incomplete, lacks the block, has a
        # malformed or unclosed block). That is not a clean review: refuse the merge before anything is
        # recorded so the round can be re-run, never certify PASS on a review that did not happen.
        raise LedgerError(
            f"round {n} cannot be merged: no reviewer produced a valid findings block "
            f"({'; '.join(w for w in warnings)}). Re-run the review; the ledger was not changed."
        )
    if several:
        bad = sorted(rid for rid, ok in block_ok.items() if not ok)
        missing = sorted(set(expected_reviewers or ()) - set(ids))
        if bad or missing:
            raise LedgerError(
                f"round {n} cannot be merged: every reviewer needs a valid findings block "
                f"(invalid: {', '.join(bad) or 'none'}; no report: {', '.join(missing) or 'none'}); "
                "the ledger was not changed"
            )
        ledger_files.check_round(ledger, doc_text)
        if expected_reviewers is None:
            warnings.append("reviewer coverage was not checked")
        warnings += [
            f"{f['_reviewer']} ({f['id']}): file or lines unknown, so a revision cannot clear it"
            for f in all_findings
            if not (f["path"] and f["span"])
        ]
    existing = list(ledger["rows"])
    new_lids: list[str] = []
    refound: list[str] = []
    regressed: list[str] = []
    cleared: list[str] = []
    cluster_info: list[dict] = []
    members_by_lid: dict[str, list[dict]] = {}
    reopened_by: dict[str, list[str]] = {}
    if several:
        placed = ledger_files.place(ledger, all_findings, doc_text, n)
        new_lids, refound, regressed = (
            placed["new"],
            placed["refound"],
            placed["regressed"],
        )
        cluster_info, members_by_lid = placed["clusters"], placed["_members"]
        reopened_by = placed["_reopened_by"]
    for group in [] if several else fnd.cluster(all_findings):
        match = None
        for row in existing:
            view = _view(row)
            if any(fnd.same_defect(m, view) for m in group):
                match = row
                break
        member_recs = [
            {
                "round": n,
                "reviewer_id": m["_reviewer"],
                "fid": m["id"],
                "blocking": bool(m["blocking"]),
            }
            for m in group
        ]
        if match is None:
            first = group[0]
            refs = sorted({t for m in group for t in m["refs_norm"]})
            row = {
                "lid": f"L{len(ledger['rows']) + 1}",
                "fp": first["fp"],
                "blocking": any(m["blocking"] for m in group),
                "severity_max": max(
                    (m["severity"] for m in group), key=lambda s: _SEV_RANK[s]
                ),
                "category": first["category"],
                "confidence": "single",
                "status": "open",
                "anchor": first.get("anchor"),
                "anchor2": first.get("anchor2"),
                "span": list(first["span"]) if first["span"] else None,
                "span2": list(first["span2"]) if first["span2"] else None,
                "refs": refs,
                "claim": first["claim"],
                "members": member_recs,
                "history": [{"round": n, "event": "opened"}],
            }
            if row["anchor"] is None:
                # shortcut: an anchor-less row has no span, so it clusters only by refs and a revision
                # never moves it to resolved_check (it stays open until `ledger defer`); `location` is
                # display only. Upgrade when ledger/2 (issue 1040) stores the location.
                row["location"] = _citation_text(first)
            row["confidence"] = _confidence(row)
            ledger["rows"].append(row)
            new_lids.append(row["lid"])
            event = "opened"
        else:
            row = match
            row["members"].extend(member_recs)
            # The current report's classification decides: a defect a reviewer now keeps only
            # as a warning or note no longer fails the review. Earlier blocking calls stay in
            # members and severity_max as history.
            current = any(m["blocking"] for m in group)
            # Several clusters of one round can match the same row: combine them, so a
            # nonblocking cluster reported last cannot mask a blocking one.
            row["blocking"] = (
                (row["blocking"] or current) if row["lid"] in refound else current
            )
            row["severity_max"] = max(
                [row["severity_max"], *[m["severity"] for m in group]],
                key=lambda s: _SEV_RANK[s],
            )
            row["confidence"] = _confidence(row)
            # Re-anchor on the current report: a mapped span can point at the start of a
            # longer replacement while the defect now sits farther down it.
            current = next((m for m in group if m["span"]), None)
            if current is not None:
                row["anchor"] = current.get("anchor")
                row["anchor2"] = current.get("anchor2")
                row["span"] = list(current["span"])
                row["span2"] = list(current["span2"]) if current["span2"] else None
            row["history"].append({"round": n, "event": "refound"})
            refound.append(row["lid"])
            event = "refound"
            if row["status"] in ("resolved_check", "resolved"):
                row["status"] = "regressed"
                regressed.append(row["lid"])
                event = "regressed"
        members_by_lid.setdefault(row["lid"], []).extend(group)
        cluster_info.append(
            {
                "lid": row["lid"],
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
        )
    for row in ledger["rows"]:
        if row["status"] == "resolved_check" and row["lid"] not in members_by_lid:
            row["status"] = "resolved"
            row["history"].append({"round": n, "event": "cleared"})
            cleared.append(row["lid"])
    for rid, p in priors:
        try:
            row = _row(ledger, p["prior"])
        except LedgerError:
            warnings.append(f"{rid}: prior line names unknown id {p['prior']}")
            continue
        row["history"].append(
            {
                "round": n,
                "event": "prior_note",
                "reviewer_id": rid,
                "status": p["status"],
            }
        )
    brief = _brief_ids(ledger)
    for lid in brief:
        if _unlocated(_row(ledger, lid)):
            warnings.append(f"{lid}: {_unlocated_text(_row(ledger, lid))}")
    verdict = "FAIL" if brief else "PASS"
    extra: dict = {}
    if several:
        unlocated = all(_unlocated(_row(ledger, lid)) for lid in brief)
        extra = {
            "needs_person": brief if brief and unlocated else [],
            "_reopened_by": reopened_by,
        }
    decision = _decision(ledger, verdict, n)
    ledger["rounds"].append(
        {
            "n": n,
            **(
                {
                    "files": ledger_files.hashes(doc_text),
                    "doc_sha256": ledger_files.digest(ledger_files.hashes(doc_text)),
                }
                if several
                else {"doc_sha256": sha256_text(doc_text)}
            ),
            "reviewers": entries,
            "verdict": verdict,
            "decision": decision,
            "brief_ids": brief,
        }
    )
    return {
        "verdict": verdict,
        "decision": decision,
        "brief_ids": brief,
        "new": new_lids,
        "refound": refound,
        "regressed": regressed,
        "cleared": cleared,
        "clusters": cluster_info,
        "block_ok": block_ok,
        "warnings": warnings,
        "_members": members_by_lid,
        **extra,
    }


def mark_fixed(
    ledger: dict, fixmap: Sequence[dict], touched: Callable[[dict], bool]
) -> dict:
    """Move the open rows the fix map names as applied, and the revision touched, to resolved_check."""
    n = ledger["rounds"][-1]["n"]
    out: dict[str, list[str]] = {
        "resolved_check": [],
        "named_not_touched": [],
        "rejected": [],
        "unknown": [],
    }
    for item in fixmap:
        try:
            row = _row(ledger, item["id"])
        except LedgerError:
            out["unknown"].append(item["id"])
            continue
        if row["status"] not in ("open", "regressed"):
            continue
        if item["action"] == "applied":
            if touched(row):
                row["status"] = "resolved_check"
                row["history"].append({"round": n, "event": "resolved_check"})
                out["resolved_check"].append(row["lid"])
            else:
                row["history"].append({"round": n, "event": "named_not_touched"})
                out["named_not_touched"].append(row["lid"])
        else:
            row["history"].append({"round": n, "event": "rejected_by_reviser"})
            out["rejected"].append(row["lid"])
    return out


def apply_revision(
    ledger: dict, old_text: str, new_text: str, fixmap: Sequence[dict]
) -> dict:
    """Apply a revision: move rows the fix map names as applied (and a hunk touches) to resolved_check; keep spans current."""
    if ledger["schema"] == SCHEMA_FILES:
        raise LedgerError(
            "a review-ledger/2 is revised with --old-files and --new-files"
        )
    if not ledger["rounds"]:
        raise LedgerError("no review round has been merged yet")
    n = ledger["rounds"][-1]["n"]
    expected = ledger["rounds"][-1].get("doc_sha256")
    if expected and sha256_text(old_text) != expected:
        # Spans index the reviewed text; mapping them through a diff of any other text would
        # mark unrelated rows touched and could clear them on the next round.
        raise LedgerError(
            f"--old is not the document round {n} reviewed (sha256 mismatch); the ledger was not changed"
        )
    ops = fnd.opcodes(old_text, new_text)
    out = mark_fixed(
        ledger,
        fixmap,
        lambda row: (
            fnd.hunks_touch(row.get("span"), ops)
            or fnd.hunks_touch(row.get("span2"), ops)
        ),
    )
    for row in ledger["rows"]:
        for key in ("span", "span2"):
            mapped = fnd.map_span(row.get(key), ops)
            row[key] = list(mapped) if mapped else None
    return out


def defer(ledger: dict, lid: str, reason: str) -> None:
    """Human command: park a finding. The stored decision of the last round is recomputed without it."""
    row = _row(ledger, lid)
    row["status"] = "deferred"
    n = ledger["rounds"][-1]["n"] if ledger["rounds"] else 0
    row["history"].append({"round": n, "event": "deferred", "reason": reason})
    if ledger["rounds"]:
        last = ledger["rounds"][-1]
        last["brief_ids"] = [i for i in last.get("brief_ids", []) if i != lid]
        if not last["brief_ids"]:
            last["verdict"], last["decision"] = "PASS", "PASS"


def verdict(ledger: dict) -> dict:
    if not ledger["rounds"]:
        raise LedgerError("no review round has been merged yet")
    last = ledger["rounds"][-1]
    return {
        "verdict": last["verdict"],
        "decision": last["decision"],
        "brief_ids": list(last.get("brief_ids", [])),
        "round": last["n"],
    }


def capture(ledger: dict, n: int, source: str = "") -> dict:
    """Capture matrix (review-capture/1) of one whole-document round."""
    rnd = next((r for r in ledger["rounds"] if r["n"] == n), None)
    if rnd is None:
        raise LedgerError(f"round {n} is not in the ledger")
    occasions = [e["reviewer_id"] for e in rnd["reviewers"]]
    defects = []
    for row in ledger["rows"]:
        members = [m for m in row["members"] if m["round"] == n]
        if not members:
            continue
        by = {m["reviewer_id"] for m in members}
        defects.append(
            {
                "key": row["lid"],
                "blocking": any(m["blocking"] for m in members),
                "captured_by": [o for o in occasions if o in by],
            }
        )
    return {
        "schema": CAPTURE_SCHEMA,
        "source": source,
        "round": n,
        "doc_sha256": rnd["doc_sha256"],
        "occasions": occasions,
        "defects": defects,
    }


def _stoprule_records(report_text: str) -> tuple[list[dict], str]:
    """The ledger fence of a stoprule report as (records, fence text); refuses a malformed fence."""
    lines = report_text.splitlines()
    start = next(
        (i for i, ln in enumerate(lines) if ln.strip() == _STOPRULE_FENCE_OPEN), None
    )
    if start is None:
        raise StopruleMapError("no-fence: the report has no stoprule-ledger block")
    end = next(
        (j for j in range(start + 1, len(lines)) if lines[j].strip() == "```"), None
    )
    if end is None:
        raise StopruleMapError(
            "unclosed-fence: the stoprule-ledger block has no closing fence"
        )
    body = [ln for ln in lines[start + 1 : end] if ln.strip()]
    records = []
    for n, raw in enumerate(body, start=1):
        try:
            rec = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise StopruleMapError(
                f"non-json-line: ledger line {n} is not JSON: {exc.msg}"
            ) from exc
        if not isinstance(rec, dict) or "k" not in rec:
            raise StopruleMapError(f"non-json-line: ledger line {n} has no 'k' key")
        records.append(rec)
    return records, "\n".join(body)


def _stoprule_dump(rec: dict) -> str:
    return json.dumps(rec, ensure_ascii=False, sort_keys=True)


def _stoprule_claim_ids(records: list[dict]) -> None:
    """Refuse a claim id that is missing, not text, empty or repeated: rows would collide."""
    seen: set[str] = set()
    for claim in (r for r in records if r["k"] == "claim"):
        cid = claim.get("id")
        if not isinstance(cid, str) or not cid.strip() or cid in seen:
            raise StopruleMapError(
                f"duplicate-id: a claim id is missing or repeated ({cid!r})"
            )
        seen.add(cid)


def _range_id(begin: dict, hunk: Sequence[int]) -> str:
    return f"R{begin.get('review')}H{hunk[0]}-{hunk[1]}"


def _stoprule_due_ranges(begin: dict, seal: dict, records: list[dict]) -> list:
    """The two unclaimed ranges the audit of a version 1 report was due to check. Same picks as
    the H items of `audit_items` in stoprule.py: the report's own seed chooses them."""
    claimed: set[int] = set()
    for mark in (r for r in records if r["k"] == "mark"):
        claimed.update(mark.get("quote_lines", []))
    seed = sha256_text(f"{begin.get('nonce')}|{begin.get('review')}|{seal['sha256']}")
    rng = random.Random(int(sha256_text(f"{seed}|audit"), 16))
    total = begin.get("spec_lines", 0)
    hunks = [h["new"] for h in begin.get("hunks", [])]
    windows = [[a, min(a + 4, total)] for a in range(1, total + 1, 5)]
    hunks, windows = (
        [r for r in ranges if claimed.isdisjoint(range(r[0], r[1] + 1))]
        for ranges in (hunks, windows)
    )
    rng.shuffle(hunks)
    rng.shuffle(windows)
    picked = hunks[:2]
    for window in windows:
        if len(picked) < 2 and window not in picked:
            picked.append(window)
    return picked


def _stoprule_open_ids(begin: dict, seal: dict, records: list[dict]) -> list[str]:
    """The ids a version 1 report leaves open: claims and earlier items that are confirmed or
    unchecked, and line ranges confirmed by the auditor, never reviewed or never answered."""
    finals = [r for r in records if r["k"] == "final"]
    audits = [r for r in records if r["k"] == "audit"]
    statuses = {"confirmed", "confirmed-audit", "unresolved-prior", "unconfirmed"}
    statuses.add("pending")
    ranges = [r["hunk"] for r in records if r["k"] == "uncovered"]
    ranges += [a["hunk"] for a in audits if "hunk" in a and a.get("real") is True]
    # A valid audit reply records every item and an invalid one records nothing.
    if not audits:
        statuses.add("minor-form")
        blocked = {"confirmed", "confirmed-audit", "unresolved-prior"}
        if not any(f.get("status") in blocked for f in finals):  # an audit was due
            statuses |= {"minor", "late-found"}
            ranges += _stoprule_due_ranges(begin, seal, records)
    opened = [str(f.get("id")) for f in finals if f.get("status") in statuses]
    return opened + [_range_id(begin, h) for h in sorted(set(map(tuple, ranges)))]


def _stoprule_legacy_closure(begin: dict, seal: dict, records: list[dict]) -> None:
    """Refuse a version 1 report with a FAIL in its history, whatever its own verdict: a
    blocker closed there by a label alone must not import as resolved."""
    if begin.get("v", 1) >= 2 or not any(
        h.get("verdict") == "verdict: FAIL" for h in begin.get("history", [])
    ):
        return
    closed = [
        str(r.get("id"))
        for r in records
        if r["k"] == "final" and r.get("status") == "resolved"
    ]
    opened = _stoprule_open_ids(begin, seal, records)
    raise StopruleMapError(
        "legacy-closure: this old report has a FAIL in its history, so a blocker may have been "
        f"closed by a label alone; open ids: {', '.join(opened) or 'none'}; "
        f"ids closed by label: {', '.join(closed) or 'none'}"
    )


def from_stoprule(report_text: str) -> dict:
    """Map a finalized spec-panel-stoprule report into a review-ledger/1 dict (one round, digest set).

    Raises StopruleMapError, with the case name first in the message, when the report cannot map:
    no-fence, unclosed-fence, non-json-line, no-begin, bad-begin, no-sentinel, digest-mismatch, unsealed,
    seal-mismatch, duplicate-id, not-finalized, legacy-closure, unmappable-status, audit-hunk,
    uncovered-hunk, incomplete-verdict, verdict-mismatch. The full tamper check (chain links, grade replay, recomputed final and verdict
    records) stays with `stoprule.py check`; this function mirrors only the exact, short checks.
    shortcut: the result holds one round numbered by the stoprule review, so merge_round refuses
    every round on a ledger with a stoprule digest (its round number would not follow len(rounds)+1);
    upgrade when a stoprule loop must continue on the shared stack
    (issues 1004 or 1043).
    """
    records, fence = _stoprule_records(report_text)
    digest = sha256_text(fence)
    begin = next((r for r in records if r["k"] == "begin"), None)
    if begin is None:
        raise StopruleMapError("no-begin: the ledger has no begin record")
    sentinel = None
    for ln in report_text.splitlines():
        m = _STOPRULE_SENTINEL.match(ln.strip())
        if m:
            sentinel = dict(f.split("=", 1) for f in m.group(1).split() if "=" in f)
    if sentinel is None:
        raise StopruleMapError("no-sentinel: the report has no stoprule sentinel line")
    if sentinel.get("ledger") != digest[:12]:
        raise StopruleMapError(
            "digest-mismatch: the sentinel ledger= value is not the first 12 hex characters "
            "of the sha256 of the ledger block"
        )
    seal = next((r for r in records if r["k"] == "seal"), None)
    if seal is None:
        raise StopruleMapError("unsealed: the ledger has no seal record")
    reviewer_hash = sha256_text(
        "\n".join(
            _stoprule_dump(r) for r in records if r["k"] in _STOPRULE_REVIEWER_KINDS
        )
    )
    if seal.get("sha256") != reviewer_hash:
        raise StopruleMapError(
            "seal-mismatch: the reviewer lines differ from the sealed hash"
        )
    _stoprule_claim_ids(records)
    vrec = next((r for r in records if r["k"] == "verdict"), None)
    if vrec is None:
        raise StopruleMapError("not-finalized: the ledger has no verdict record")
    _stoprule_legacy_closure(begin, seal, records)
    range_rows = {r.get("id") for r in records if r["k"] == "final" and "hunk" in r}
    if any(
        r.get("k") == "audit"
        and "hunk" in r
        and r.get("real") is True
        and _range_id(begin, r["hunk"]) not in range_rows
        for r in records
    ):
        raise StopruleMapError(
            "audit-hunk: a real unclaimed audit hunk has no final record, so mapping would drop it"
        )
    if any(
        r["k"] == "uncovered" and _range_id(begin, r["hunk"]) not in range_rows
        for r in records
    ):
        raise StopruleMapError(
            "uncovered-hunk: an uncovered-hunk record has no final record, so mapping would drop it"
        )
    if vrec.get("reason") == "incomplete":
        raise StopruleMapError(
            "incomplete-verdict: the stoprule verdict is FAIL incomplete; its cause has no final record"
        )
    claims = {r["id"]: r for r in records if r["k"] == "claim" and "id" in r}
    for key in ("review", "cap"):
        if type(begin.get(key)) is not int:
            raise StopruleMapError(
                f"bad-begin: the begin record has no integer '{key}'"
            )
    n = begin["review"]
    if not 1 <= n <= begin["cap"]:
        raise StopruleMapError(
            f"bad-begin: review {n} of cap {begin['cap']} is not between 1 and the cap"
        )
    rows: list[dict] = []
    for f in (r for r in records if r["k"] == "final"):
        mapped = STOPRULE_STATUS_MAP.get(f.get("status"))
        if mapped is None:
            raise StopruleMapError(
                f"unmappable-status: {f.get('id')} has stoprule status {f.get('status')!r}, "
                "which has no review-ledger/1 status"
            )
        status, blocking = mapped
        label = str(claims.get(f.get("id"), {}).get("claimed") or "").upper()
        quote = (
            f.get("quote")
            if isinstance(f.get("quote"), str) and f.get("quote").strip()
            else None
        )
        row = {
            "lid": f"L{len(rows) + 1}",
            "fp": (f.get("qh") or sha256_text(str(f.get("id"))))[:16],
            "blocking": blocking,
            "severity_max": label if label in _SEV_RANK else "MAJOR",
            "category": "other",
            "confidence": "single",
            "status": status,
            "anchor": quote,
            "anchor2": None,
            "span": None,
            "span2": None,
            "refs": [],
            "claim": f.get("outcome") or "",
            "members": [
                {
                    "round": n,
                    "reviewer_id": "stoprule",
                    "fid": f.get("id"),
                    "blocking": blocking,
                }
            ],
            "history": [
                {
                    "round": n,
                    "event": "stoprule_import",
                    "source_status": f.get("status"),
                    "trail": f.get("trail", []),
                }
            ],
            "source_id": f.get("id"),
        }
        if quote is None or "hunk" in f:  # a line range is located by its row id
            row["location"] = f"stoprule:{f.get('id')}"
        rows.append(row)
    ledger = {
        "schema": SCHEMA,
        "doc": begin.get("spec_path"),
        "cap_reviews": begin["cap"],
        "rounds": [],
        "rows": rows,
        "digest": {"source": "stoprule-ledger", "sha256": digest},
    }
    brief = _brief_ids(ledger)
    verdict_value = vrec.get("value")
    if verdict_value not in ("PASS", "FAIL") or (verdict_value == "FAIL") != bool(
        brief
    ):
        raise StopruleMapError(
            f"verdict-mismatch: stoprule verdict {verdict_value!r} does not follow from "
            f"{len(brief)} blocking mapped row(s)"
        )
    ledger["rounds"].append(
        {
            "n": n,
            "doc_sha256": begin.get("spec_sha"),
            "reviewers": [
                {
                    "reviewer_id": "stoprule",
                    "model": vrec.get("grader_model"),
                    "report": None,
                    "report_sha256": digest,
                    "block_ok": True,
                }
            ],
            "verdict": verdict_value,
            "decision": _decision(ledger, verdict_value, n),
            "brief_ids": brief,
        }
    )
    return ledger


def _quote(s: Any) -> str:
    return json.dumps(s, ensure_ascii=False)


def _citation_text(finding: dict) -> str | None:
    """Display text path:line_start-line_end of a finding's first citation, or None."""
    cits = finding.get("citations")
    c = cits[0] if isinstance(cits, list) and cits else None
    if not isinstance(c, dict):
        return None
    return f"{c.get('path')}:{c.get('line_start')}-{c.get('line_end')}"


UNLOCATED = (
    "its quote was not found in the document, so a revision cannot clear it; "
    "check the finding and run `ledger defer`"
)


def _unlocated_text(row: dict) -> str:
    if "path" not in row:
        return UNLOCATED
    return (
        "its file or lines are unknown, so a revision cannot clear it; "
        "check the finding and run `ledger defer`"
    )


def _unlocated(row: dict) -> bool:
    if "path" in row:  # review-ledger/2: located means file and lines are both known
        return not (row["path"] and row.get("span"))
    return row.get("anchor") is not None and not (row.get("span") or row.get("span2"))


def _file_line(path: str | None, span: Sequence[int] | None) -> str:
    where = (
        f"{path or 'unknown'}:{span[0] + 1}-{span[1]}" if span else path or "unknown"
    )
    return f"- file: {where}"


def render_merged_report(
    ledger: dict,
    result: dict,
    doc_path: str | None,
    doc_text: str | Mapping[str, str],
    n: int,
) -> str:
    """The merged report the reviser and the next reviewer read (written by the coordinator script)."""
    rnd = next(r for r in ledger["rounds"] if r["n"] == n)
    cap = ledger["cap_reviews"]
    members = result.get("_members", {})
    out: list[str] = [
        f"review: {n} of {cap}",
        f"# Merged review {n} (coordinator script; panel of {len(rnd['reviewers'])} reviewers)",
        *(
            [f"candidate: {doc_path} sha256 {sha256_text(doc_text)}"]
            if isinstance(doc_text, str)
            else [
                f"candidate: {p} sha256 {sha256_text(t)}" for p, t in doc_text.items()
            ]
        ),
        "reviewers:",
    ]
    for e in rnd["reviewers"]:
        out.append(
            f"- {e['reviewer_id']}: report {e.get('report')}, block ok {str(e['block_ok']).lower()}"
        )
    out += [
        "",
        "## Ledger",
        "",
        "| lid | status | blocking | confidence | severity | refs | reviewers |",
        "|---|---|---|---|---|---|---|",
    ]
    for row in ledger["rows"]:
        who = sorted({m["reviewer_id"] for m in row["members"]})
        out.append(
            f"| {row['lid']} | {row['status']} | {'yes' if row['blocking'] else 'no'} | {row['confidence']} | {row['severity_max']} | "
            f"{', '.join(row.get('refs') or []) or '-'} | {', '.join(who)} |"
        )
    brief = result["brief_ids"]
    out += ["", "## Blocking findings", ""]
    if not brief:
        out += ["none.", ""]
    for lid in brief:
        row = _row(ledger, lid)
        out += [f"### {lid}", ""]
        if _unlocated(row):
            out += [f"warning: {_unlocated_text(row)}", ""]
        cur = members.get(lid, [])
        by = result.get("_reopened_by", {}).get(lid)
        if cur:
            for m in cur:
                out += [
                    f"#### {lid}.{m['_reviewer']} ({m['id']})",
                    "",
                    f"- claim: {m['claim']}",
                    f"- anchor: {_quote(m['anchor'])}"
                    if m.get("anchor") is not None
                    else f"- location: {_citation_text(m) or '-'}",
                ]
                if "path" in m:
                    out.append(_file_line(m["path"], m["span"]))
                if m.get("anchor2"):
                    out.append(f"- anchor2: {_quote(m['anchor2'])}")
                out.append("")
            if by:
                out += [f"- also reopened by {'; '.join(by)}", ""]
        else:
            out += [
                f"#### {lid} (reopened by {'; '.join(by)})"
                if by
                else f"#### {lid} (open from an earlier review, not reported again in this one)",
                "",
                f"- claim: {row.get('claim', '')}",
                f"- anchor: {_quote(row['anchor'])}"
                if row.get("anchor") is not None
                else f"- location: {row.get('location') or '-'}",
            ]
            if row.get("anchor2"):
                out.append(f"- anchor2: {_quote(row['anchor2'])}")
            if "path" in row:
                out.append(_file_line(row["path"], row.get("span")))
            out.append("")
    out += ["## Other findings", ""]
    others = [r for r in ledger["rows"] if not r["blocking"]]
    if not others:
        out.append("none.")
    for row in others:
        out.append(
            f"- {row['lid']} ({row['severity_max']}, {row['status']}, {row['confidence']}): {row.get('claim', '')}"
        )
        if "path" in row:
            out.append("  " + _file_line(row["path"], row.get("span")))
        by = result.get("_reopened_by", {}).get(row["lid"])
        if by:
            out.append(f"  - reopened by {'; '.join(by)}")
    if result.get("decision") == "ESCALATE":
        # At the review cap the loop stops: no Reviser brief, so a reviser reading this report
        # is never told to start another fix cycle.
        out += [
            "",
            "## Escalation",
            "",
            f"Review {n} of {cap} still has open blocking findings: {', '.join(brief)}. "
            "Escalate to the user with these findings; do not start another fix cycle.",
        ]
        out += ["", f"verdict: {result['verdict']}"]
        return "\n".join(out) + "\n"
    if result.get("needs_person"):
        out += [
            "",
            "## Needs a person",
            "",
            f"needs a person: defer or locate {', '.join(result['needs_person'])}",
            "",
            f"verdict: {result['verdict']}",
        ]
        return "\n".join(out) + "\n"
    out += ["", "## Reviser brief", ""]
    out.append(
        f"Blocking finding ids: {', '.join(brief)}."
        if brief
        else "Blocking finding ids: none."
    )
    out += ["", REVISER_RULES, "", f"verdict: {result['verdict']}"]
    return "\n".join(out) + "\n"
