"""Score the saved records of one freeze (issue 1104).

`run.py score` loads this file by path. It reads only the records and the manifest of
one freeze and returns numbers, ids and fixed words: no issue text, no model reply and
no failure message. Standard library only.
"""

from __future__ import annotations

import json
import statistics
from collections import Counter
from pathlib import Path

ARMS = ("baseline", "wordrank", "panel", "jev")
DECIDING = ("s0", "holdout", "s1k")  # s10k is reported and never decides
SETS = DECIDING + ("s10k",)
AT_10K = ("wordrank", "jev")  # measured at 10,000; the other two are projected there
FINISHED = ("ok", "invalid")
KINDS = ("Duplicate", "Overlap", "Related", "Blocked by", "Blocks", "None")
TOKENS = ("input", "cache_write", "cache_read", "output")
RETENTION = ("full_text", "index_line", "union")

# The projection of the research report, Finding C.
SCREEN_INPUT_PER_100 = 125_600
JUDGE_INPUT = 82_900
FLAGGED_PER_JUDGE = 5.5
FLAGGED_LOW = 47
FLAGGED_SHARE_HIGH = 0.123


def total(values):
    """The sum of the figures that exist; None, never zero, when there are none."""
    known = [v for v in values if v is not None]
    return sum(known) if known else None


def read_records(folder: Path, pairs: list) -> list[dict | None]:
    """One record per pair of the set, in the manifest's order; None when missing."""
    records = []
    for new, existing in pairs:
        path = folder / f"p{new}-{existing}.json"
        records.append(
            json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None
        )
    return records


def finished(record: dict | None) -> dict | None:
    """The attempt that produced a finished record, if one did."""
    if record and record["status"] in FINISHED:
        return record["attempts"][-1]
    return None


def counts(attempts: list[dict], partial: bool = False) -> dict:
    """Token sums. In an unfinished attempt a zero means nothing was reported."""
    row = {}
    for name in TOKENS:
        value = total(a["tokens"].get(name) for a in attempts)
        row[name] = (value or None) if partial else value
    for name in ("input", "output"):
        row[f"jev_{name}"] = total(a.get("jev_tokens", {}).get(name) for a in attempts)
    return row


def measured_row(arm: str, set_name: str, pairs: list, records: list) -> dict:
    finals = [a for a in map(finished, records) if a]
    attempts = [a for r in records if r for a in r["attempts"]]
    other = [a for a in attempts if not any(a is f for f in finals)]
    infra = [a for a in other if a.get("infra_failure")]
    unavailable = [a for a in other if not a.get("infra_failure")]
    # At 10,000 these two judge nothing; the others do, if the coordinator runs them.
    screen_only = set_name == "s10k" and arm in AT_10K
    answered = sum(bool(r) and r["status"] == "ok" for r in records)
    judged = 0 if screen_only else answered  # pairs a judge gave a usable answer on
    row = {
        "arm": arm,
        "set": set_name,
        "kind": "measured",
        "pairs": len(pairs),
        "records": dict(
            Counter(r["status"] if r else "missing" for r in records),
        ),
        "recorded": sum(r is not None for r in records),
        "answered": answered,
        "judged": judged,
        "finished": len(finals),
        "found": sum(a["found"] is True for a in finals) if judged else None,
        "misses": [
            {"new": new, "target": target}
            for (new, target), record in zip(pairs, records)
            if (a := finished(record)) and a["found"] is False
        ],
        "target_flagged": total(
            None
            if a.get("target_flagged") is None
            else int(a["target_flagged"] is True)
            for a in finals
        ),
        "target_kinds": {
            kind: sum(a.get("target_kind") == kind for a in finals) if judged else None
            for kind in KINDS
        },
        "seconds": {
            stage: {
                "sum": round(sum(a["seconds"][stage] for a in finals), 3),
                "median": round(
                    statistics.median(a["seconds"][stage] for a in finals), 3
                ),
            }
            if finals
            else None
            for stage in ("screen", "judge", "total")
        },
        "input_total": total(a.get("input_total") for a in finals),
        "tokens": counts(finals),
        "infra_attempts": {"count": len(infra), **counts(infra, partial=True)},
        "unavailable_attempts": {
            "count": len(unavailable),
            **counts(unavailable, partial=True),
        },
        "calls": sum(a.get("calls", 0) for a in attempts),
        "retries": sum(a.get("retries", 0) for a in attempts),
        "served": sorted(
            {m for a in attempts for m in a.get("served", []) + a.get("jev_served", [])}
        ),
    }
    if arm == "wordrank":
        row["retention"] = retention(pairs, records)
    if arm == "panel":
        seats: dict = {}
        for attempt in finals:
            for seat in attempt.get("seats", []):
                entry = seats.setdefault(seat["model"], {"records": 0, "found": 0})
                entry["records"] += 1
                entry["found"] += seat["found"] is True
        row["seats"] = seats
    if arm == "jev":
        row["jev_probabilities"] = jev_numbers(finals)
    row["per_pair"] = [
        pair_row(new, target, record) for (new, target), record in zip(pairs, records)
    ]
    return row


def jev_numbers(finals: list[dict]) -> dict | None:
    """What Jev returned for the labelled target of each finished pair."""
    targets = [a["jev_target"] for a in finals if "jev_target" in a]
    if not targets:
        return None
    return {
        "measured": len(targets),
        "lowest_score": min(t["score"] for t in targets),
        "median_score": statistics.median(t["score"] for t in targets),
        "worst_rank": max(t["rank"] for t in targets),
        "median_kept": statistics.median(t["kept"] for t in targets),
        "candidates": max(t["candidates"] for t in targets),
    }


def retention(pairs: list, records: list) -> dict:
    """Which targets each word list kept, known before any model call."""
    known = [
        ({"new": new, "target": target}, record["attempts"][-1]["retention"])
        for (new, target), record in zip(pairs, records)
        if record and "retention" in record["attempts"][-1]
    ]
    return {
        name: {
            "measured": len(known),
            "kept": sum(kept[name] for _, kept in known),
            "lost": [pair for pair, kept in known if not kept[name]],
        }
        for name in RETENTION
    }


def pair_row(new: int, target: int, record: dict | None) -> dict:
    attempt = finished(record) or {}
    lists = record["attempts"][-1].get("retention", {}) if record else {}
    return {
        "kept": lists.get("union"),  # this pair's own word lists; None elsewhere
        "new": new,
        "target": target,
        "status": record["status"] if record else "missing",
        "found": attempt.get("found"),
        "jev_score": attempt.get("jev_target", {}).get("score"),
        "target_flagged": attempt.get("target_flagged"),
        "target_kind": attempt.get("target_kind"),
        "input_total": attempt.get("input_total"),
        "seconds": round(attempt["seconds"]["total"], 3) if attempt else None,
    }


def usable(baseline: list) -> bool:
    """A set decides only when every baseline record is good and it found a target."""
    return all(r and r["status"] == "ok" for r in baseline) and any(
        r["attempts"][-1]["found"] for r in baseline
    )


def verdict(baseline: list, candidate: list) -> str:
    if not usable(baseline):
        return "no verdict"
    for base, record in zip(baseline, candidate):
        if not record or record["status"] != "ok":
            return "fail"
        if base["attempts"][-1]["found"] and not record["attempts"][-1]["found"]:
            return "fail"
    return "pass"


def overall(words: list[str]) -> str:
    if "fail" in words:
        return "fail"
    return "no verdict" if "no verdict" in words else "pass"


def deciding_totals(records: dict) -> dict | None:
    """Input tokens and time over the deciding sets; None unless every record is good."""
    every = [r for set_name in DECIDING for r in records[set_name]]
    if not every or not all(r and r["status"] == "ok" for r in every):
        return None
    finals = [finished(r) for r in every]
    return {
        "input_total": sum(a["input_total"] for a in finals),
        "seconds": round(sum(a["seconds"]["total"] for a in finals), 3),
    }


def standing(every: list) -> dict:
    """What one arm really has over the deciding sets; a figure with no record is None."""
    finals = [a for a in map(finished, every) if a]
    good = [finished(r) for r in every if r and r["status"] == "ok"]
    return {
        "pairs": len(every),
        "recorded": sum(r is not None for r in every),
        "finished": len(finals),
        "answered": len(good),
        "found": sum(a["found"] is True for a in good) if good else None,
        "input_total": total(a.get("input_total") for a in finals),
        "seconds": round(sum(a["seconds"]["total"] for a in finals), 3)
        if finals
        else None,
    }


def projection(seats: int | None) -> list[dict]:
    """The current check at 1,000 and 10,000 issues; the panel at 10,000."""
    rows = []
    for issues in (1000, 10000):
        for case, flagged in (
            ("low", FLAGGED_LOW),
            ("high", round(issues * FLAGGED_SHARE_HIGH)),
        ):
            judges = flagged / FLAGGED_PER_JUDGE
            screen = issues // 100 * SCREEN_INPUT_PER_100
            judge = round(judges * JUDGE_INPUT)
            rows.append(
                {
                    "arm": "baseline",
                    "kind": "projected",
                    "issues": issues,
                    "case": case,
                    "flagged": flagged,
                    "judges": round(judges, 1),
                    "screen_input": screen,
                    "judge_input": judge,
                    "input_total": screen + judge,
                }
            )
    if seats:
        rows += [
            {
                **row,
                "arm": "panel",
                "seats": seats,
                **{
                    name: row[name] * seats
                    for name in ("screen_input", "judge_input", "input_total")
                },
            }
            for row in rows
            if row["issues"] == 10000
        ]
    return rows


def score(conf: dict, freeze: dict, records_dir: Path) -> dict:
    """The results of one freeze from the records under ``records_dir``."""
    pairs = {s: conf["pairs"] for s in SETS}
    pairs["holdout"] = conf.get("holdout", {}).get("pairs", [])
    records = {
        arm: {s: read_records(records_dir / arm / s, pairs[s]) for s in SETS}
        for arm in ARMS
    }
    rows, incomplete = [], []
    for arm in ARMS:
        for set_name in SETS:
            found = records[arm][set_name]
            expected = set_name != "s10k" or arm in AT_10K
            if not expected and not any(found):
                continue  # projected instead
            rows.append(measured_row(arm, set_name, pairs[set_name], found))
            missing = [
                f"p{new}-{existing}"
                for (new, existing), record in zip(pairs[set_name], found)
                if not record
            ]
            if missing:
                incomplete.append({"arm": arm, "set": set_name, "missing": missing})
    verdicts = {}
    for arm in ARMS[1:]:
        words = {s: verdict(records["baseline"][s], records[arm][s]) for s in DECIDING}
        verdicts[arm] = {**words, "overall": overall(list(words.values()))}
    totals = {arm: deciding_totals(records[arm]) for arm in ARMS}
    ranking = sorted(
        (
            {"arm": arm, **totals[arm]}
            for arm in verdicts
            if verdicts[arm]["overall"] == "pass"
        ),
        key=lambda r: (r["input_total"], r["seconds"]),
    )
    return {
        "schema": "issue1104-results/1",
        "freeze_id": freeze["id"],
        "git_commit": freeze.get("git_commit", ""),
        "parallel_calls": conf["settings"]["parallel_calls"],
        "pairs": {s: len(pairs[s]) for s in SETS},
        "blocked": freeze.get("blocked", []),
        "not_run": [a for a in ARMS if not any(any(records[a][s]) for s in SETS)],
        "incomplete": incomplete,
        "usable_sets": {s: usable(records["baseline"][s]) for s in DECIDING},
        "rows": rows,
        "verdicts": verdicts,
        "totals": totals,
        "standing": {
            arm: standing([r for s in DECIDING for r in records[arm][s]])
            for arm in ARMS
        },
        "ranking": ranking,
        "winner": ranking[0]["arm"] if ranking else None,
        "projected": projection(conf.get("panel_seats")),
    }
