"""Model combinations of the /sc:handoff eval (design section 8.4, MR section 7.4).

The panel arms are rows of a past review-panel study, copied into
``data/past-panels.json`` with their report line; this module only maps, filters and
counts them.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from superclaude.cli.review.handoff.roles import (
    BARRED_CLASSES,
    SOURCE_TIERS,
    load_roles,
)

ARMS_SCHEMA = "handoff-arms/1"
MIN_PANELS = 15
UNIVERSE_SIZE = 10
# model -> why: left out of every arm, sweep, probe and judge pair of the eval
NO_ARM = {
    "glm-5.4": "is not tested, by the owner's order of 2026-12-23: \"remove glm 5.4 "
    'from all testing"',
}
# model -> why: Stage P seats no combination that holds it, whatever its route proof
KEPT_OUT = {
    "qwen4-max": "stays out of the command's seat lists (OD-15) until the owner says"
}
CONTROLS = (
    {"arm_id": "C0", "panel": None, "row": "control: no review, draft-1 as written"},
    {"arm_id": "C1", "panel": "handoff-review", "row": "control: production panel"},
)


class CombosError(Exception):
    """The inputs cannot give the arms of the study."""


def build_arms(
    tiers_path: Path,
    past_panels_path: Path,
    id_map_path: Path,
    *,
    roles_path: Path | None = None,
    allow_derived: bool = False,
) -> dict[str, Any]:
    """Return the body of ``arms.json``: the arms and every dropped row with its reason.

    ``roles_path`` None reads the packaged roles file. ``allow_derived`` (OD-14 option A)
    fills a shortfall with rows that are not citable, each labelled ``derived``.
    """
    raw = Path(tiers_path).read_bytes()
    tiers = json.loads(raw)
    universe = {m for t in SOURCE_TIERS for m in tiers["aliases"][t]["models"]}
    if len(universe) != UNIVERSE_SIZE:
        raise CombosError(
            f"{', '.join(SOURCE_TIERS)} hold {len(universe)} models, "
            f"expected {UNIVERSE_SIZE}"
        )
    in_roles = {  # the models Stage P can seat: a passed route proof, not kept out
        m
        for m, entry in load_roles(roles_path, tiers).models.items()
        if entry["route_proof"]["passed"] and m not in KEPT_OUT
    }
    past = json.loads(Path(past_panels_path).read_text(encoding="utf-8"))
    id_map = json.loads(Path(id_map_path).read_text(encoding="utf-8"))
    dropped: list[dict[str, str]] = []

    def drop(row: dict[str, Any], reason: str) -> None:
        dropped.append({"arm_id": row["arm_id"], "reason": reason})

    def barred(model: str | None) -> str | None:
        if model is None:
            return "holds a model the id map drops"
        if (cls := tiers["classes"].get(model)) in BARRED_CLASSES:
            return f"{model} has class {cls}"
        if model in NO_ARM:
            return f"{model} {NO_ARM[model]}"
        if model not in universe:
            return f"{model} is outside {', '.join(SOURCE_TIERS)}"
        return None

    def arm(row: dict[str, Any], kind: str) -> dict[str, Any] | None:
        models = [id_map.get(m, m) for m in row["models"]]
        if reason := next(filter(None, map(barred, models)), None):
            drop(row, reason)
            return None
        return {
            "arm_id": row["arm_id"],
            "kind": kind,
            "models": models,
            "provenance": {
                "report": past["report"],
                "line": row["report_line"],
                "row": row["row_label"],
            },
            "stage_p": all(m in in_roles for m in models),
            **({"note": row["note"]} if "note" in row else {}),
        }

    panels: list[dict[str, Any]] = []
    seen: dict[frozenset[str], str] = {}
    # citable rows first, so a derived arm only ever fills what they leave open
    for row in sorted(past["panels"], key=lambda r: "not_citable" in r):
        if not (built := arm(row, "panel")):
            continue
        key = frozenset(built["models"])
        why = row.get("not_citable")
        if len(key) < len(built["models"]):
            drop(row, "repeats a model")
        elif key in seen:
            drop(row, f"same models as {seen[key]}")
        elif why and not (allow_derived and len(panels) < MIN_PANELS):
            drop(row, why)
        else:
            if why:
                built.update(derived=True, rationale=why)
            seen[key] = row["arm_id"]
            panels.append(built)
    if len(panels) < MIN_PANELS:
        raise CombosError(
            f"shortfall: {len(panels)} distinct-model past panels are citable, "
            f"{MIN_PANELS} are needed ({MIN_PANELS - len(panels)} short); dropped: "
            + "; ".join(f"{d['arm_id']}: {d['reason']}" for d in dropped)
        )
    repeats = [
        {**built, "same_model_by_design": True}
        for row in past["repeat_panels"]
        if (built := arm(row, "repeat"))
    ]
    # the owner, chat, 2026-12-24, verbatim: "Yes add Qwen 4 max to the study". No past
    # panel holds it, so each added combination has a reason; it sits once in each (it
    # is a large model) and always as the second seat, so one more reply per case serves
    added = [
        {
            "arm_id": row["arm_id"],
            "kind": "added",
            "models": list(row["models"]),
            "provenance": {"row": row["why"]},
            "stage_p": all(m in in_roles for m in row["models"]),
        }
        for row in past.get("added", [])
    ]
    controls = [
        {
            "arm_id": c["arm_id"],
            "kind": "control",
            "models": [],
            "panel": c["panel"],
            "provenance": {"row": c["row"]},
            "stage_p": True,
        }
        for c in CONTROLS
    ]
    return {
        "schema": ARMS_SCHEMA,
        "tiers_sha256": hashlib.sha256(raw).hexdigest(),
        "universe": sorted(universe),
        "arms": panels + repeats + added + controls,
        "dropped": dropped,
    }
