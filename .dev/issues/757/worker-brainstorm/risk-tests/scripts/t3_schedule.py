"""T3: cron gap arithmetic and the false-'unhealthy' rate of the health limit. Pure simulation; touches nothing."""

from __future__ import annotations

import json
import random
import sys

DAYS, MISS = 7, 0.02
TIMEOUT_MIN = 3  # coordinator wait
LIMITS = (15, 25, 33)


def cron_gaps_star_11() -> list[int]:
    minutes = list(range(0, 60, 11))  # what `*/11 * * * *` means in cron
    return [b - a for a, b in zip(minutes, minutes[1:])] + [60 - minutes[-1] + minutes[0]]


def stamp_gated_gaps(span_min: int = 24 * 60) -> list[int]:
    """Cron runs every minute; the tick runs only if >= 11 minutes passed since the last tick."""
    last, ticks = None, []
    for m in range(span_min):
        if last is None or m - last >= 11:
            ticks.append(m)
            last = m
    return [b - a for a, b in zip(ticks, ticks[1:])]


def tick_times(kind: str, total_min: int) -> list[int]:
    if kind == "cron*/11":
        return [h * 60 + m for h in range(total_min // 60 + 1) for m in range(0, 60, 11)]
    return list(range(0, total_min, 11))


def false_unhealthy(kind: str, limit: int, seed: int) -> dict:
    """Watchman alive all week; 2 percent of ticks are missed. Share of coordinator timeouts that call it dead."""
    rng = random.Random(seed)
    total = DAYS * 24 * 60
    good = [t for t in tick_times(kind, total) if rng.random() >= MISS]
    checks = range(TIMEOUT_MIN, total, TIMEOUT_MIN)
    bad, i, last = 0, 0, None
    for c in checks:
        while i < len(good) and good[i] <= c:
            last, i = good[i], i + 1
        if last is None or c - last > limit:
            bad += 1
    n = len(checks)
    return {"checks": n, "false_unhealthy": bad, "rate_pct": round(100 * bad / n, 3)}


def detection_delay(kind: str, limit: int, seed: int, trials: int = 2000) -> dict:
    """Watchman dies at a random moment; minutes until a coordinator timeout first calls it unhealthy."""
    rng = random.Random(seed)
    delays = []
    for _ in range(trials):
        total = 6 * 60
        die = rng.uniform(60, 5 * 60)
        ticks = [t for t in tick_times(kind, total) if t <= die]
        last = ticks[-1]
        c = next(c for c in range(TIMEOUT_MIN, 6 * 60 + 200, TIMEOUT_MIN) if c > die and c - last > limit)
        delays.append(c - die)
    return {"mean_min": round(sum(delays) / len(delays), 1), "max_min": round(max(delays), 1)}


if __name__ == "__main__":
    seed = int(sys.argv[1])
    out = {
        "seed": seed,
        "cron_star_11_gaps": cron_gaps_star_11(),
        "stamp_gated_gap_set": sorted(set(stamp_gated_gaps())),
        "ticks_per_hour": {"cron*/11": 6, "stamp-gated": round(60 / 11, 2)},
        "false_unhealthy": {
            f"{k}/limit{lim}": false_unhealthy(k, lim, seed) for k in ("cron*/11", "gated") for lim in LIMITS
        },
        "detection_delay_min": {f"gated/limit{lim}": detection_delay("gated", lim, seed) for lim in LIMITS},
    }
    print(json.dumps(out))
