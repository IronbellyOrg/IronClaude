"""The scores of the grader evaluation, from `results.jsonl` alone (issue 1438).

`build_scores` composes every arm offline from the per-model run pools, builds the item matrix of
each arm, and applies the measures, the pass rule, the hypothesis answers, the best-passing order,
the fallback branch and the family coverage of `analysis-plan.md`. Running it twice over the same
rows gives the same numbers (the bootstrap uses a fixed seed). Only the majority mode of an arm
can make it pass; the other modes are reported.
"""

from __future__ import annotations

import json
from collections.abc import Mapping, Sequence
from typing import Any

from superclaude.cli.review.grader_eval import arms as arms_mod
from superclaude.cli.review.grader_eval import batches, scoring
from superclaude.cli.review.grader_eval import freeze as freeze_mod

SCHEMA = "grader-eval-scores/1"
SCORES_FILE = "scores.json"


def _claims(data: Mapping[str, Any]) -> dict[str, list[str]]:
    return {b["batch"]: batches.claim_ids(b) for b in data["batches"]}


def _repeats(doc: Mapping[str, Any]) -> int:
    return int(doc["repeats"]["gold"])


def _matrix(arm, pools, data, doc, mode):
    composed = {
        b["batch"]: arms_mod.compose_arm(arm, pools, b["batch"], _repeats(doc), mode)
        for b in data["batches"]
    }
    return scoring.item_matrix(_claims(data), composed, _repeats(doc)), composed


def _used_rows(arm, pools, data, doc):
    out = []
    for b in data["batches"]:
        for r in range(1, _repeats(doc) + 1):
            for model, call in arms_mod.seat_calls(arm["seats"], r):
                row = pools.get(model, {}).get(b["batch"], {}).get(call)
                if row is not None:
                    out.append(
                        {
                            "parsed": row.get("parsed"),
                            "canary_ok": row.get("canary_ok"),
                            "valid": row.get("status") == "valid",
                        }
                    )
    return out


def _costs(composed):
    seconds = [r["seconds"] for reps in composed.values() for r in reps]
    tokens = [r["tokens"] for reps in composed.values() for r in reps]
    return seconds, tokens


def build_scores(
    doc: Mapping[str, Any],
    data: Mapping[str, Any],
    rows: Sequence[Mapping[str, Any]],
    tiers: Mapping[str, Any],
    *,
    study_id: str,
    freeze_root: str,
    resamples: int = 10000,
    margin: tuple[int, int] = scoring.MARGIN,
) -> dict[str, Any]:
    pools = arms_mod.pools_from_rows(rows)
    gold = next(a for a in doc["arms"] if a["kind"] == "gold")
    gold_matrix, _ = _matrix(gold, pools, data, doc, gold["mode"])
    ref = scoring.reference(gold_matrix)
    usable, n = scoring.usable_share(ref)
    primary: dict[str, dict[str, list[str]]] = {}
    arm_rows: dict[str, dict[str, Any]] = {}
    for arm in doc["arms"]:
        matrix, composed = _matrix(arm, pools, data, doc, arm["mode"])
        primary[arm["id"]] = matrix
        seconds, tokens = _costs(composed)
        summary = scoring.summarize(
            matrix,
            ref,
            gold_matrix,
            attempts=_used_rows(arm, pools, data, doc),
            seconds=seconds,
            tokens=tokens,
            resamples=resamples,
        )
        modes = {}
        for mode in doc["modes"]:
            mode_matrix, _ = _matrix(arm, pools, data, doc, mode)
            k, total = scoring.consistency(mode_matrix)
            modes[mode] = {
                "k": k,
                "n": total,
                "tie_share": scoring.tie_share(mode_matrix),
            }
        arm_rows[arm["id"]] = {
            "kind": arm["kind"],
            "seats": arm["seats"],
            "mode": arm["mode"],
            "shippable": arm["shippable"],
            **summary,
            "modes": modes,
        }
    verdict = scoring.classify(gold_matrix, primary, *margin)
    for arm_id, v in verdict["arms"].items():
        arm_rows[arm_id]["passes"] = v["passes"]
    by_id = {a["id"]: a for a in doc["arms"]}

    def candidate(arm_id: str) -> dict[str, Any]:
        r = arm_rows[arm_id]
        return {
            "arm_id": arm_id,
            "k": r["consistency"]["k"],
            "n": r["consistency"]["n"],
            "seats": len(by_id[arm_id]["seats"]),
            "tokens": r["median_tokens"],
            "seconds": r["median_seconds"],
        }

    passing = [
        a for a in doc["arms"] if arm_rows[a["id"]]["passes"] and a["kind"] != "gold"
    ]
    larger = [a["id"] for a in passing if a["kind"] == "larger"]
    smaller = [a["id"] for a in passing if a["kind"] == "smaller"]
    shippable_small = [
        a["id"] for a in passing if a["kind"] == "smaller" and a["shippable"]
    ]
    order = [
        c["arm_id"]
        for c in scoring.best_passing([candidate(i) for i in larger + smaller])
    ]
    branch = "pass" if shippable_small else "fallback"
    shipped = shippable_small if branch == "pass" else larger
    classes = tiers["classes"]
    families = sorted(set(classes.values()))
    coverage = {}
    for family in families:
        grader_arms = [
            i for i in shipped if family not in {classes[m] for m in by_id[i]["seats"]}
        ]
        coverage[family] = grader_arms
    return {
        "schema": SCHEMA,
        "study_id": study_id,
        "freeze_root": freeze_root,
        "result": verdict["result"],
        "margin": list(margin),
        "n_items": n,
        "reference": {
            "usable": usable,
            "n": n,
            "available": scoring.reference_available(usable, n),
            "k_opus": verdict["k_opus"],
        },
        "arms": arm_rows,
        "first_hypothesis": {"passing": larger, "answer": bool(larger)},
        "second_hypothesis": {"passing": smaller, "answer": bool(smaller)},
        "best_passing": order,
        "fallback": {
            "branch": branch,
            "shipped_candidates": shipped,
            "larger_families_passing": sorted(
                {classes[m] for i in larger for m in by_id[i]["seats"]}
            ),
            "family_coverage": coverage,
            "uncovered_families": [f for f, a in coverage.items() if not a],
        },
    }


def write_scores(
    layout: freeze_mod.Layout, study_id: str | None = None, resamples: int = 10000
) -> dict[str, Any]:
    """Compute the scores of the study from its `results.jsonl` and write `scores.json` beside it."""
    study = study_id or freeze_mod.study_id_of(layout)
    doc = arms_mod.load_arms(
        layout.path(freeze_mod.ARMS_FILE), layout.path(freeze_mod.TIERS_FILE)
    )
    data = batches.load_cases(layout.path(freeze_mod.CASES_FILE))
    tiers = arms_mod.load_tiers(layout.path(freeze_mod.TIERS_FILE))
    rows = [
        r
        for r in freeze_mod.read_rows(layout, study)
        if r.get("scored") is True and r.get("study") == study
    ]
    root = freeze_mod.stored_root(layout, study)
    scores = build_scores(
        doc, data, rows, tiers, study_id=study, freeze_root=root, resamples=resamples
    )
    out = freeze_mod.storage_dir(layout, study) / SCORES_FILE
    out.write_text(
        json.dumps(scores, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return scores
