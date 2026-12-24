"""Arms of the grader evaluation and offline panel composition (issue 1438).

An arm is one grader setup: one seat (solo) or two or three seats whose verdicts are combined
by `superclaude.cli.review.grader.aggregate`. The arm rules are in
`tests/review/grader_eval/analysis-plan.md`; `derive_arms` builds the list from the tier file,
and `arms.json` is that list plus one accepted effort per model. Panel repeats are composed
offline from the per-model run pools, because seats are independent calls.
"""

from __future__ import annotations

import itertools
import json
from collections import Counter
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

from superclaude.cli.review.grader import aggregate
from superclaude.cli.review.grader_eval.batches import EVAL_DIR

SCHEMA = "grader-eval-arms/1"
STUDY_ID = "grader-eval-1438-2"
# Owner, chat, 2026-12-23: "remove glm 5.4 from all testing." No arm seats an excluded model and
# `validate_arms` refuses an arms file that lists one, so no stage or preflight can call it.
EXCLUDED_MODELS = ("glm-5.4",)
MODES = ("majority", "unanimous", "average")
PRIMARY_MODE = "majority"
EFFORT = "high"
REPEATS = {"gold": 5, "larger": 5, "smaller": 10}
SEAT_LIMIT = 3
GOLD_FAMILY = "opus"
LARGER_TIERS = ("tier1a", "tier1b")
SMALLER_TIERS = ("tier2", "tier2b", "tier3", "tier4", "tier5a", "tier5b", "tier5c")
TIERS_PATH = Path(__file__).resolve().parents[1] / "data/review-tiers.default.json"
ARMS_PATH = EVAL_DIR / "arms.json"


class ArmsError(Exception):
    """The arms file breaks a rule of the study."""


def load_tiers(path: Path | str = TIERS_PATH) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _ordered(tiers: dict[str, Any], names: Sequence[str]) -> list[str]:
    seen: dict[str, None] = {}
    for name in names:
        for model in tiers["aliases"][name]["models"]:
            seen.setdefault(model)
    return list(seen)


def model_groups(tiers: dict[str, Any]) -> dict[str, list[str]]:
    """The gold model, the larger models and the smaller models, each in tier order, without the
    excluded models."""
    classes = tiers["classes"]
    every = _ordered(tiers, list(tiers["aliases"]))
    gold = [m for m in every if classes.get(m) == GOLD_FAMILY][:1]
    larger = [
        m
        for m in _ordered(tiers, LARGER_TIERS)
        if m not in gold and m not in EXCLUDED_MODELS
    ]
    smaller = [
        m
        for m in _ordered(tiers, SMALLER_TIERS)
        if m not in gold and m not in larger and m not in EXCLUDED_MODELS
    ]
    return {"gold": gold, "larger": larger, "smaller": smaller}


def model_tier(tiers: dict[str, Any], model: str) -> str:
    """The first tier of the tier file that lists the model."""
    for name, row in tiers["aliases"].items():
        if model in row["models"]:
            return name
    raise ArmsError(f"model {model} is not in the tier file")


def _arm(
    tiers: dict[str, Any], kind: str, seats: Sequence[str], effort: str
) -> dict[str, Any]:
    return {
        "id": "+".join(seats),
        "kind": kind,
        "seats": list(seats),
        "models": sorted(set(seats)),
        "tiers": [model_tier(tiers, m) for m in seats],
        "effort": effort,
        "mode": PRIMARY_MODE,
        "shippable": kind != "gold" and len(seats) <= SEAT_LIMIT,
    }


def derive_arms(tiers: dict[str, Any], effort: str = EFFORT) -> list[dict[str, Any]]:
    """Every arm of the analysis plan: gold solo, larger solos, and for the smaller models every
    solo, every same-model pair, every pair of two families and every triple of three families
    built from the first smaller model of each family in tier order."""
    groups = model_groups(tiers)
    classes = tiers["classes"]
    arms = [_arm(tiers, "gold", [m], effort) for m in groups["gold"]]
    arms += [_arm(tiers, "larger", [m], effort) for m in groups["larger"]]
    small = groups["smaller"]
    arms += [_arm(tiers, "smaller", [m], effort) for m in small]
    arms += [_arm(tiers, "smaller", [m, m], effort) for m in small]
    arms += [
        _arm(tiers, "smaller", [a, b], effort)
        for a, b in itertools.combinations(small, 2)
        if classes[a] != classes[b]
    ]
    firsts: dict[str, str] = {}
    for m in small:
        firsts.setdefault(classes[m], m)
    arms += [
        _arm(tiers, "smaller", list(t), effort)
        for t in itertools.combinations(firsts.values(), 3)
    ]
    return arms


def build_document(
    tiers: dict[str, Any], effort: str = EFFORT, study_id: str = STUDY_ID
) -> dict[str, Any]:
    groups = model_groups(tiers)
    models = {
        m: {
            "tier": model_tier(tiers, m),
            "family": tiers["classes"][m],
            "size": size,
            "effort": effort,
        }
        for size, names in groups.items()
        for m in names
    }
    return {
        "schema": SCHEMA,
        "study_id": study_id,
        "modes": list(MODES),
        "primary_mode": PRIMARY_MODE,
        "repeats": dict(REPEATS),
        "models": models,
        "arms": derive_arms(tiers, effort),
    }


def validate_arms(data: dict[str, Any], tiers: dict[str, Any]) -> None:
    """Refuse an arms file with a model missing from the tier file or excluded from testing, a bad
    mode or seat count, a duplicate arm id, or no gold arm."""
    if data.get("schema") != SCHEMA:
        raise ArmsError(f"schema must be {SCHEMA}")
    listed = {m for row in tiers["aliases"].values() for m in row["models"]}
    for model in data["models"]:
        if model in EXCLUDED_MODELS:
            raise ArmsError(f"model {model} is excluded from testing")
        if model not in listed or model not in tiers["classes"]:
            raise ArmsError(f"model {model} is not in the tier file")
    ids = [a["id"] for a in data["arms"]]
    if len(set(ids)) != len(ids):
        raise ArmsError("duplicate arm id")
    for arm in data["arms"]:
        if not 1 <= len(arm["seats"]) <= SEAT_LIMIT:
            raise ArmsError(f"arm {arm['id']}: needs 1 to {SEAT_LIMIT} seats")
        if arm["mode"] not in MODES:
            raise ArmsError(f"arm {arm['id']}: unknown mode {arm['mode']}")
        for model in arm["seats"]:
            if model not in data["models"]:
                raise ArmsError(f"arm {arm['id']}: model {model} is not listed")
    if sum(a["kind"] == "gold" for a in data["arms"]) != 1:
        raise ArmsError("the study needs exactly one gold arm")


def load_arms(
    path: Path | str = ARMS_PATH, tiers_path: Path | str = TIERS_PATH
) -> dict[str, Any]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    validate_arms(data, load_tiers(tiers_path))
    return data


def prune(data: dict[str, Any], removed: Sequence[str]) -> dict[str, Any]:
    """The arms file without the removed models and every arm that seats one of them."""
    gone = set(removed)
    return {
        **data,
        "models": {m: v for m, v in data["models"].items() if m not in gone},
        "arms": [a for a in data["arms"] if not gone & set(a["seats"])],
    }


def pools_from_rows(
    rows: Sequence[Mapping[str, Any]],
) -> dict[str, dict[str, dict[int, Any]]]:
    """Run pools from terminal result rows: model, then batch (the row's `case`), then call number
    (the row's `repeat`)."""
    pools: dict[str, dict[str, dict[int, Any]]] = {}
    for row in rows:
        pools.setdefault(row["model"], {}).setdefault(row["case"], {})[
            int(row["repeat"])
        ] = row
    return pools


def seat_calls(seats: Sequence[str], repeat: int) -> list[tuple[str, int]]:
    """The call each seat uses for repeat r (1 based): a model seated once uses call r; a model
    seated twice uses calls 2r - 1 and 2r, so its two seats are two distinct calls."""
    seated = Counter(seats)
    used: Counter[str] = Counter()
    out = []
    for model in seats:
        used[model] += 1
        out.append((model, (repeat - 1) * seated[model] + used[model]))
    return out


def compose_repeat(
    arm: Mapping[str, Any],
    pools: Mapping[str, Any],
    batch_id: str,
    repeat: int,
    mode: str | None = None,
) -> dict[str, Any]:
    """One composed repeat. A seat whose row is missing or not valid makes the whole repeat
    INVALID; the remaining seats are never aggregated."""
    mode = mode or arm["mode"]
    calls = seat_calls(arm["seats"], repeat)
    rows = [pools.get(m, {}).get(batch_id, {}).get(n) for m, n in calls]
    out: dict[str, Any] = {
        "repeat": repeat,
        "seats": [{"model": m, "call": n} for m, n in calls],
        "status": "INVALID",
        "verdicts": None,
        "seconds": None,
        "tokens": None,
    }
    if any(r is None or r.get("status") != "valid" for r in rows):
        return out
    out["status"] = "valid"
    out["verdicts"] = aggregate(
        {f"s{i}": r["verdicts"] for i, r in enumerate(rows, start=1)}, mode
    )
    seconds = [r.get("seconds") for r in rows]
    tokens = [(r.get("tokens_in"), r.get("tokens_out")) for r in rows]
    if all(s is not None for s in seconds):
        out["seconds"] = max(seconds)
    if all(a is not None and b is not None for a, b in tokens):
        out["tokens"] = sum(a + b for a, b in tokens)
    return out


def compose_arm(
    arm: Mapping[str, Any],
    pools: Mapping[str, Any],
    batch_id: str,
    repeats: int | None = None,
    mode: str | None = None,
) -> list[dict[str, Any]]:
    """The composed repeats of one arm on one batch (5 by default)."""
    n = repeats if repeats is not None else REPEATS["gold"]
    return [compose_repeat(arm, pools, batch_id, r, mode) for r in range(1, n + 1)]


def compose_all(
    data: Mapping[str, Any],
    pools: Mapping[str, Any],
    batch_ids: Sequence[str],
    mode: str | None = None,
) -> dict[str, dict[str, list[dict[str, Any]]]]:
    """Every arm of the file, each listed with its composed repeats per batch."""
    return {
        arm["id"]: {b: compose_arm(arm, pools, b, mode=mode) for b in batch_ids}
        for arm in data["arms"]
    }
