"""`superclaude review debate`: lower a disputed blocker only through checked agent replies.

The contract is docs/reference/review-panel-callers.md, "Debate of disputed findings (review-debate/1)".
"""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Mapping, Sequence

import click

from superclaude.cli.review import findings as fnd
from superclaude.cli.review import panel as pnl
from superclaude.cli.review.decide.pipeline.resolve import seat_agent

ADVOCATE_SEAT = "decide-seat-gpt-6-1-terra"
JUDGE_SEAT = "decide-seat-claude-sonnet-5-6"
SEATS = ("advocate-for", "advocate-against", "judge")
SEAT_AGENTS = dict(zip(SEATS, (ADVOCATE_SEAT, ADVOCATE_SEAT, JUDGE_SEAT)))
PROTECTED = ("data-loss", "safety")  # any member: the whole group is left out
NEVER_LOWERED = PROTECTED + ("other",)  # any blocker or any reply line
MAX_BLOCKERS = 5
# Copied from the "Grading check" bullet of the review-loop prompts file.
GRADING_SENTENCES = (
    "Blocking needs a sentence that holds with no further assumption: two stated texts that contradict "
    "each other, a stated text that causes data loss or breaks a security or safety boundary, or a stated "
    "text that an acceptance criterion cannot pass.",
    "Grade it Medium when the sentence needs a guess that the implementer picks the worse of two readings "
    "the text allows, or when the finding is a requirement the document never states (a missing "
    "restriction, an undefined state, an unspecified edge case) rather than a stated text that does harm.",
)


class Refused(click.ClickException):
    """A refusal; the message starts with its code. Exit 1 for a reply or rewrite, 2 for input."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(f"{code}: {message}")
        self.code = code
        reply = code.startswith("E-REPLY") or code in ("E-EVIDENCE", "E-REWRITE")
        self.exit_code = 1 if reply else 2


def seat_models(tiers: Mapping) -> dict[str, str]:
    """{seat agent: model id} for each debate seat that exactly one tier-file model names."""
    out = {}
    for agent in (ADVOCATE_SEAT, JUDGE_SEAT):
        ids = [m for m in tiers["names"] if seat_agent(m) == agent]
        if len(ids) == 1:
            out[agent] = ids[0]
    return out


def read_reports(pairs: Sequence[str], resolution: object) -> list[dict]:
    """The `REVIEWER_ID=PATH` reports, each with a valid findings block and a reviewer of the resolution."""
    try:
        known = {r["reviewer_id"] for r in resolution["reviewers"]}
        resolved = resolution["schema"] == pnl.RESOLUTION_SCHEMA
        resolved = resolved and isinstance(resolution["environment"], str)
    except (KeyError, TypeError):
        resolved = False
    if not resolved:
        raise Refused("E-RESOLUTION", "not a panel resolution")
    reports: list[dict] = []
    for pair in pairs:
        rid, _, path = pair.partition("=")
        if (
            not fnd.ID.match(rid)
            or not path
            or rid in {r["reviewer_id"] for r in reports}
        ):
            raise Refused(
                "E-REPORT", f"need a distinct safe REVIEWER_ID=PATH, got {pair!r}"
            )
        try:
            raw = Path(path).read_bytes()
            text = raw.decode("utf-8")
            parsed = fnd.parse_block(text)
            json.dumps(parsed["findings"], ensure_ascii=False).encode("utf-8")
        except (OSError, UnicodeError) as exc:
            raise Refused("E-REPORT", f"cannot read {path}: {exc}") from exc
        if not parsed["ok"]:
            raise Refused("E-REPORT", f"{path}: {parsed['errors'][0]['msg']}")
        if rid not in known:
            raise Refused(
                "E-RESOLUTION", f"reviewer {rid} is not in the panel resolution"
            )
        reports.append(
            {
                "reviewer_id": rid,
                "path": os.path.abspath(path),
                "sha256": hashlib.sha256(raw).hexdigest(),
                "findings": parsed["findings"],
            }
        )
    if len(reports) < 2:
        raise Refused("E-REPORT", "a debate needs at least two reports")
    return reports


def groups(reports: Sequence[dict], doc_text: str) -> list[list[dict]]:
    """Every finding group, as `review merge` makes them; each member carries `_reviewer`."""
    return fnd.cluster(
        [
            dict(fnd.annotate(f, doc_text), _reviewer=r["reviewer_id"])
            for r in reports
            for f in r["findings"]
        ]
    )


def _quotes(finding: Mapping) -> list[str]:
    return [q for q in (finding.get("anchor"), finding.get("anchor2")) if q]


def _once(finding: Mapping, doc_text: str) -> bool:
    """Every quote of the finding, `anchor` included, occurs exactly once in the document."""
    return bool(finding.get("anchor")) and all(
        len(fnd.locate(doc_text, q)) == 1 for q in _quotes(finding)
    )


def _reason(members, blockers, matches, doc_text) -> str | None:
    """Why a disputed group is not debated (the order is the contract's), or None."""
    if len({b["_reviewer"] for b in blockers}) > 1:
        return "agreed-blocking"
    if any(m["severity"] == "CRITICAL" for m in members):
        return "critical"
    if any(m["category"] in PROTECTED for m in members):
        return "protected-category"
    if any(b["category"] == "other" for b in blockers):
        return "other-category"
    counts = [len(fnd.locate(doc_text, q)) for b in blockers for q in _quotes(b)]
    if 0 in counts or not all(b.get("anchor") for b in blockers):
        return "unlocated"
    if any(c > 1 for c in counts):
        return "repeated-quote"
    return None if all(matches) else "no-direct-match"


def _note(finding: Mapping) -> dict:
    keys = ("category", "claim", "anchor", "anchor2")
    return {
        "reviewer_id": finding["_reviewer"],
        "finding_id": finding["id"],
        **{k: finding.get(k) for k in keys},
    }


def select(
    reports: Sequence[dict],
    doc_text: str,
    environment: str,
    models: Mapping[str, str],
) -> tuple[list[dict], list[dict]]:
    """(items to debate, left-out blockers with their reason) over the disputed groups."""
    items: list[dict] = []
    left_out: list[dict] = []
    for number, members in enumerate(groups(reports, doc_text), 1):
        votes: dict[str, bool] = {}
        for m in members:
            votes[m["_reviewer"]] = votes.get(m["_reviewer"], False) or m["blocking"]
        if len(set(votes.values())) < 2:
            continue
        blockers = [m for m in members if m["blocking"]]
        matches = []
        for blocker in blockers:
            first: dict[str, dict] = {}  # one direct match per dissenter
            for other in members:
                if (
                    not votes[other["_reviewer"]]
                    and _once(blocker, doc_text)
                    and _once(other, doc_text)
                    and fnd.same_defect(blocker, other)
                ):
                    first.setdefault(other["_reviewer"], other)
            matches.append(list(first.values()))
        if environment != "gateway":
            reason = "environment"
        elif not all(a in models for a in SEAT_AGENTS.values()):
            reason = "no-seat-model"
        else:
            reason = _reason(members, blockers, matches, doc_text)
        if not reason and len(items) + len(blockers) > MAX_BLOCKERS:
            reason = "over-limit"
        if reason:
            left_out += [
                {
                    "group": number,
                    "reviewer_id": b["_reviewer"],
                    "finding_id": b["id"],
                    "reason": reason,
                }
                for b in blockers
            ]
            continue
        original = [
            {
                "reviewer_id": m["_reviewer"],
                "finding_id": m["id"],
                "blocking": m["blocking"],
                "category": m["category"],
            }
            for m in members
        ]
        for blocker, notes in zip(blockers, matches):
            items.append(
                {
                    "id": f"Q{len(items) + 1}",
                    "group": number,
                    **_note(blocker),
                    "notes": [_note(n) for n in notes],
                    "original_votes": original,
                }
            )
    return items, left_out
