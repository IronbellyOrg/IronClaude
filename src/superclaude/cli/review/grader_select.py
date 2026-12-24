"""Family separation and grader selection for the shared review panel (issue 1438).

A grader and the judge it serves never share a model family. The family of a model is its entry
in the `classes` map of the tier file; a model without an entry has no family and every function
here fails closed (`UnknownFamily`). `select_grader` resolves candidate panel templates with the
judge's whole family excluded (`hard_exclude`), refuses a stand-in seat, re-checks the family
separation on the result, and returns the first candidate whose resolution equals an arm that the
evaluation found to pass (`data/review-grader-evaluated.json`). It edits nothing in `panel.py`.
"""

from __future__ import annotations

import json
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

from superclaude.cli.review import panel as pnl

EVALUATED_SCHEMA = "review-grader-evaluated/1"
EVALUATED_PATH = Path(__file__).resolve().parent / "data/review-grader-evaluated.json"
PASS_MODE = "majority"


class GraderSelectError(Exception):
    """A grader selection was refused."""


class UnknownFamily(GraderSelectError):
    """A model has no entry in the `classes` map of the tier file."""


class FamilyCollision(GraderSelectError):
    """No candidate gives a grader of another family than the judge; `reasons` says why each failed."""

    def __init__(self, message: str, reasons: Sequence[str] = ()) -> None:
        super().__init__(message)
        self.reasons = list(reasons)


def model_family(model: str, tiers: Mapping[str, Any]) -> str:
    """The family of a model (its `classes` entry); `UnknownFamily` when it has none."""
    family = tiers.get("classes", {}).get(model)
    if not isinstance(family, str) or not family:
        raise UnknownFamily(f"model {model} has no family in the tier file classes map")
    return family


def check_family_separation(
    grader_models: Sequence[str],
    judge_models: Sequence[str],
    tiers: Mapping[str, Any],
) -> list[dict[str, str]]:
    """Every pair of a grader model and a judge model that share a family (empty when separated)."""
    out = []
    for grader in grader_models:
        for judge in judge_models:
            if model_family(grader, tiers) == model_family(judge, tiers):
                out.append(
                    {
                        "grader": grader,
                        "judge": judge,
                        "family": model_family(grader, tiers),
                    }
                )
    return out


def judge_family_models(
    judge_models: Sequence[str], tiers: Mapping[str, Any]
) -> list[str]:
    """Every model id of the judge's families, sorted (the `hard_exclude` set)."""
    families = {model_family(m, tiers) for m in judge_models}
    return sorted(m for m, f in tiers.get("classes", {}).items() if f in families)


def load_evaluated(path: Path | str | None = None) -> dict[str, Any]:
    """The evaluated passing arms (`review-grader-evaluated/1`); the packaged file by default."""
    target = Path(path) if path is not None else EVALUATED_PATH
    try:
        data = json.loads(target.read_text(encoding="utf-8"))
    except OSError as exc:
        raise GraderSelectError(f"no evaluated grader file: {target}") from exc
    if not isinstance(data, dict) or data.get("schema") != EVALUATED_SCHEMA:
        raise GraderSelectError(f"{target}: schema must be {EVALUATED_SCHEMA}")
    for arm in data.get("arms", []):
        if arm.get("mode") != PASS_MODE:
            raise GraderSelectError(
                f"{target}: arm {arm.get('id')} is not a {PASS_MODE} arm"
            )
    return data


def packaged_panels() -> list[dict[str, Any]]:
    """Every panel template the package installs, in file name order."""
    return [
        json.loads(path.read_text(encoding="utf-8"))
        for path in sorted(EVALUATED_PATH.parent.glob("review-panel.*.json"))
    ]


def shipping_figures(
    scores: Mapping[str, Any],
    tiers: Mapping[str, Any],
    panels: Sequence[Mapping[str, Any]] | None = None,
) -> dict[str, Any]:
    """The shipping figures of a study, counting an arm as shippable only when an installed
    template resolves to its seats (gateway, nothing excluded).

    The study's frozen scorer marks arms shippable by seat count alone, which is wider than its
    analysis plan ("only when a packaged panel template can express its models, its seat count
    and its aggregation mode"). Frozen files are not edited after a study ran, so the figures are
    derived here from the scores; no pass or fail verdict changes.
    """
    resolved = set()
    for panel in packaged_panels() if panels is None else panels:
        try:
            resolution = pnl.resolve(panel, tiers, "gateway", "shipping", "first")
        except (ValueError, pnl.NoModelAvailable):
            continue  # a template that does not resolve here resolves no setup
        resolved.add(tuple(sorted(r["model"] for r in resolution["reviewers"])))
    arms = scores["arms"]

    def shippable(arm_id: str) -> bool:
        arm = arms[arm_id]
        return arm["mode"] == PASS_MODE and tuple(sorted(arm["seats"])) in resolved

    small = [i for i in scores["second_hypothesis"]["passing"] if shippable(i)]
    branch = "pass" if small else "fallback"
    shipped = small or [
        i for i in scores["first_hypothesis"]["passing"] if shippable(i)
    ]
    classes = tiers["classes"]
    coverage = {
        family: [
            i for i in shipped if family not in {classes[m] for m in arms[i]["seats"]}
        ]
        for family in sorted(set(classes.values()))
    }
    return {
        "schema": "grader-eval-shipping/1",
        "study_id": scores["study_id"],
        "fallback": {
            "branch": branch,
            "shipped_candidates": shipped,
            "family_coverage": coverage,
            "uncovered_families": [f for f, a in coverage.items() if not a],
        },
    }


def _arm_for(models: Sequence[str], evaluated: Mapping[str, Any]) -> dict | None:
    want = sorted(models)
    for arm in evaluated.get("arms", []):
        if sorted(arm["seats"]) == want:
            return arm
    return None


def select_grader(
    candidates: Sequence[Mapping[str, Any]],
    judge_models: Sequence[str],
    tiers: Mapping[str, Any],
    env: str,
    run_id: str,
    evaluated: Mapping[str, Any] | Path | str | None = None,
    *,
    review_kind: str = "first",
) -> dict[str, Any]:
    """The first candidate template whose resolution is a grader of another family than every
    judge model and equals an evaluated passing arm; raises `FamilyCollision` when none does.

    Each candidate resolves with `hard_exclude` set to every model id of the judge's families, and
    `strict_distinct` only when the template declares distinct seats (a template that repeats a
    model that may repeat, such as a same-model Luna pair, is not forced apart; `resolve` never
    seats a large model twice). A resolution with a stand-in seat, or
    a seat whose model is the environment's stand-in for that tier, is refused. An explicit
    environment is required.
    """
    if not judge_models:
        raise GraderSelectError("select_grader needs at least one judge model")
    if env not in tiers["environments"]:
        raise GraderSelectError(f"unknown environment '{env}'")
    data = evaluated if isinstance(evaluated, Mapping) else load_evaluated(evaluated)
    hard = judge_family_models(judge_models, tiers)
    rejected: list[dict[str, str]] = []

    def refuse(template_id: str, reason: str) -> None:
        rejected.append({"template_id": template_id, "reason": reason})

    for panel in candidates:
        template_id = str(panel.get("template_id"))
        try:
            resolution = pnl.resolve(
                panel,
                tiers,
                env,
                run_id,
                review_kind,
                hard_exclude=hard,
                strict_distinct=bool(panel.get("distinct_across_slots")),
            )
        except (pnl.NoModelAvailable, ValueError) as exc:
            refuse(
                template_id, f"no model left after excluding the judge family: {exc}"
            )
            continue
        reviewers = resolution["reviewers"]
        # A tier that lists its own stand-in (tier4 holds Haiku) is not flagged by `resolve`.
        stand_ins = tiers["environments"][env].get("stand_ins", {})
        stand = [
            r["tier"]
            for r in reviewers
            if r["stand_in"] or r["model"] in stand_ins.get(r["tier"], [])
        ]
        if stand:
            refuse(
                template_id,
                f"stand-in seat in {', '.join(stand)} for environment {env}",
            )
            continue
        models = [r["model"] for r in reviewers]
        collisions = check_family_separation(models, judge_models, tiers)
        if collisions:
            refuse(template_id, f"family collision: {collisions[0]}")
            continue
        arm = _arm_for(models, data)
        if arm is None:
            refuse(
                template_id,
                f"the resolution {sorted(models)} equals no evaluated passing arm",
            )
            continue
        return {
            "template_id": template_id,
            "resolution": resolution,
            "arm": arm,
            "judge_models": list(judge_models),
            "judge_families": sorted({model_family(m, tiers) for m in judge_models}),
            "rejected": rejected,
        }
    reasons = [f"{r['template_id']}: {r['reason']}" for r in rejected]
    raise FamilyCollision(
        "no candidate gives an evaluated grader of another family than the judge: "
        + ("; ".join(reasons) or "no candidates"),
        reasons,
    )
