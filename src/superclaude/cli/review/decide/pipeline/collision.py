"""Whether the models of a run were independent (spec sections 6 and 11).

`models.jsonl` names the model that served each call. Two roles served by one model, or a served
model that is not proven, give "independence unknown". The gate instruments (grader, reader and
collector) are exempt from that warning, by the owner's answer of 2026-12-17 ("(a), for now";
issue 1438 may replace it), and their overlap is still written to the rows.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.pipeline import models

INSTRUMENTS = ("grader", "reader", "collector")
UNKNOWN = "independence unknown"
INDEPENDENT = "independent"


def role_of(row: dict[str, Any]) -> str:
    """The seat a call ran in; an instrument is named by its agent file or its seat."""
    agent = str((row.get("launched") or {}).get("agent") or "")
    for name in INSTRUMENTS:
        if agent == f"decide-{name}" or row.get("panel_role") == name:
            return name
    return str(row.get("panel_role") or "")


def report(run_dir: Path) -> dict[str, Any]:
    """`{"state", "overlaps"}` of the run; each overlap is also written on its rows."""
    with models.LedgerLock(Path(run_dir)):
        rows = models.rows(run_dir)
        calls = [r for r in rows if r.get("kind") == "call"]
        by_model: dict[str, set[str]] = {}
        unproven = False
        for row in calls:
            evidence = row.get("call_evidence") or {}
            served = evidence.get("served_model")
            if evidence.get("status") != "served" or not served:
                unproven = True
            if served:
                by_model.setdefault(served, set()).add(role_of(row))
        overlaps = [
            {
                "served_model": model,
                "roles": sorted(roles),
                "exempt": len(roles - set(INSTRUMENTS)) < 2,
            }
            for model, roles in sorted(by_model.items())
            if len(roles) > 1
        ]
        if overlaps:
            shared = {o["served_model"]: o for o in overlaps}
            for row in calls:
                overlap = shared.get(
                    (row.get("call_evidence") or {}).get("served_model")
                )
                if overlap:
                    row["overlap"] = {k: overlap[k] for k in ("roles", "exempt")}
            contract.write_atomic(
                Path(run_dir) / models.MODELS,
                "".join(json.dumps(row) + "\n" for row in rows),
            )
    known = calls and not unproven and all(o["exempt"] for o in overlaps)
    return {"state": INDEPENDENT if known else UNKNOWN, "overlaps": overlaps}
