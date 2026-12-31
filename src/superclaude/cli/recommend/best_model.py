"""Deterministic best_model tier selection (core R3 — NEW, no repo precedent).

Given per-model aggregated results, pick the best model under one of four tiers,
applying the 0.70 pass-rate floor for speed/cost and suppressing the hint when the
winner's confidence (separation vs runner-up) is below 0.5 (the row is then treated
as model-agnostic). Pure + deterministic; no model calls; no `anthropic` import.

Tier rules (merged-requirements.md:248-257 / research/03 §4):
  - quality:  highest pass_rate; tie-break lower mean tokens.
  - speed:    lowest mean duration among models with pass_rate > 0.70.
  - cost:     lowest mean tokens among models with pass_rate > 0.70.
  - balanced (default): normalize (1-pass_rate), tokens, duration each to [0,1]
                across the panel; weighted sum 0.5/0.25/0.25; lowest score wins.
  - confidence = the winner's lead over the runner-up on a fixed scale, clipped to
                [0,1]; if < 0.5 the hint is SUPPRESSED. A pass-rate lead of 0.20 is
                full confidence, as is a relative token or duration lead of 0.40;
                balanced is the 0.5/0.25/0.25 weighted sum of the three leads.
"""

from __future__ import annotations

QUALITY_FLOOR = 0.70
CONFIDENCE_SUPPRESS_BELOW = 0.5
# balanced composite weights: 0.5 quality, 0.25 cost, 0.25 speed.
W_QUALITY, W_COST, W_SPEED = 0.5, 0.25, 0.25
# the lead that counts as full confidence: the adoption gate's thresholds sit at half
FULL_PASS_LEAD, FULL_RELATIVE_LEAD = 0.20, 0.40


def _norm(value: float, lo: float, hi: float) -> float:
    """Min-max normalize to [0,1]; 0 when the panel has no spread."""
    if hi <= lo:
        return 0.0
    return (value - lo) / (hi - lo)


def _balanced_scores(results: dict[str, dict]) -> dict[str, float]:
    """Composite score per model (lower is better)."""
    pass_rates = [r["pass_rate"] for r in results.values()]
    tokens = [r["mean_tokens"] for r in results.values()]
    durations = [r["mean_duration_s"] for r in results.values()]
    pr_lo, pr_hi = min(1 - p for p in pass_rates), max(1 - p for p in pass_rates)
    tk_lo, tk_hi = min(tokens), max(tokens)
    du_lo, du_hi = min(durations), max(durations)
    scores: dict[str, float] = {}
    for model, r in results.items():
        scores[model] = (
            W_QUALITY * _norm(1 - r["pass_rate"], pr_lo, pr_hi)
            + W_COST * _norm(r["mean_tokens"], tk_lo, tk_hi)
            + W_SPEED * _norm(r["mean_duration_s"], du_lo, du_hi)
        )
    return scores


def _pass_lead(win: float, runner: float) -> float:
    return (win - runner) / FULL_PASS_LEAD


def _relative_lead(win: float, runner: float) -> float:
    """Signed lead of a lower-is-better value; 0 when the runner-up's value is 0."""
    return (runner - win) / runner / FULL_RELATIVE_LEAD if runner else 0.0


def _runner_up(values: dict[str, float], winner: str) -> str | None:
    """The best other candidate (values are lower-is-better), None when alone."""
    others = [m for m in values if m != winner]
    return min(others, key=lambda m: values[m]) if others else None


def _confidence(lead: float) -> float:
    """``lead`` clipped to [0,1], rounded so a lead exactly at the line is not suppressed."""
    return round(min(1.0, max(0.0, lead)), 4)


def _agnostic(tier: str, based_on, confidence: float) -> dict:
    return {
        "model": None,
        "tier": tier,
        "based_on": based_on,
        "confidence": round(confidence, 4),
        "suppressed": True,
    }


def select_best_model(
    per_model_results: dict[str, dict],
    tier: str = "balanced",
    based_on=None,
) -> dict:
    """Select the best model under `tier`, or a model-agnostic result if suppressed.

    `per_model_results` maps model -> {pass_rate, mean_tokens, mean_duration_s, ...}.
    Returns {model, tier, based_on, confidence} on a confident pick, or a
    model-agnostic result (model=None, suppressed=True) when confidence < 0.5 or no
    model clears the floor.
    """
    if not per_model_results:
        return _agnostic(tier, based_on, 0.0)

    if tier == "quality":
        # highest pass_rate, tie-break lower mean tokens.
        max_pr = max(r["pass_rate"] for r in per_model_results.values())
        top = {m: r for m, r in per_model_results.items() if r["pass_rate"] == max_pr}
        if len(top) == 1:
            winner = next(iter(top))
            metric = {m: -r["pass_rate"] for m, r in per_model_results.items()}
            runner = _runner_up(metric, winner)
            confidence = 1.0
            if runner is not None:
                confidence = _confidence(
                    _pass_lead(max_pr, per_model_results[runner]["pass_rate"])
                )
        else:
            # Quality tie: the tie-break on tokens is the real decision, so the
            # runner-up comes from the tied models, on the token scale.
            winner = min(top, key=lambda m: top[m]["mean_tokens"])
            metric = {m: top[m]["mean_tokens"] for m in top}
            runner = _runner_up(metric, winner)
            confidence = _confidence(_relative_lead(metric[winner], metric[runner]))

    elif tier in ("speed", "cost"):
        floored = {
            m: r for m, r in per_model_results.items() if r["pass_rate"] > QUALITY_FLOOR
        }
        if not floored:
            return _agnostic(tier, based_on, 0.0)
        key = "mean_duration_s" if tier == "speed" else "mean_tokens"
        metric = {m: r[key] for m, r in floored.items()}
        winner = min(metric, key=lambda m: metric[m])
        runner = _runner_up(metric, winner)
        confidence = 1.0
        if runner is not None:
            confidence = _confidence(_relative_lead(metric[winner], metric[runner]))

    else:  # balanced (default)
        tier = "balanced"
        scores = _balanced_scores(per_model_results)

        def lead(model: str) -> float:
            runner = _runner_up(scores, model)
            if runner is None:
                return 1.0
            win, run = per_model_results[model], per_model_results[runner]
            return (
                W_QUALITY * _pass_lead(win["pass_rate"], run["pass_rate"])
                + W_COST * _relative_lead(win["mean_tokens"], run["mean_tokens"])
                + W_SPEED
                * _relative_lead(win["mean_duration_s"], run["mean_duration_s"])
            )

        # the composite picks; between equal composites the larger fixed-scale lead does
        best = min(scores.values())
        winner = max((m for m in scores if scores[m] == best), key=lead)
        confidence = _confidence(lead(winner))

    if confidence < CONFIDENCE_SUPPRESS_BELOW:
        return _agnostic(tier, based_on, confidence)

    return {
        "model": winner,
        "tier": tier,
        "based_on": based_on,
        "confidence": round(confidence, 4),
    }
