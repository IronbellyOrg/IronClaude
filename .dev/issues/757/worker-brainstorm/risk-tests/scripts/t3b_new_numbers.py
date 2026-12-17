"""T3b: the owner's second set of numbers. Watchman every 25 minutes (stamp-gated), coordinator wait 3 minutes while workers
run and 45 minutes while none run. False 'watchman is dead' rate and time to notice a really dead watchman, per health limit.
Pure simulation; touches nothing."""

from __future__ import annotations

import json
import random
import sys

INTERVAL, MISS, DAYS = 25, 0.02, 7
LIMITS = (30, 45, 55, 60, 75)


def cron_star_25_gaps() -> list[int]:
    m = list(range(0, 60, 25))
    return [b - a for a, b in zip(m, m[1:])] + [60 - m[-1] + m[0]]


def waits(kind: str, total: int, rng: random.Random):
    """Coordinator check times. busy: every 3 min. idle: every 45 min. mixed: busy 8 hours a day, idle the rest."""
    t, out = 0, []
    while t < total:
        busy = kind == "busy" or (kind == "mixed" and (t % 1440) < 480)
        t += 3 if busy else 45
        out.append(t)
    return out


def false_unhealthy(kind: str, limit: int, seed: int) -> dict:
    rng = random.Random(seed)
    total = DAYS * 1440
    good = [t for t in range(0, total, INTERVAL) if rng.random() >= MISS]
    checks = waits(kind, total, rng)
    bad = i = 0
    last = None
    for c in checks:
        while i < len(good) and good[i] <= c:
            last, i = good[i], i + 1
        if last is None or c - last > limit:
            bad += 1
    return {"checks": len(checks), "false_unhealthy": bad, "rate_pct": round(100 * bad / len(checks), 3)}


def detection_delay(kind: str, limit: int, seed: int, trials: int = 1500) -> dict:
    rng = random.Random(seed)
    delays = []
    for _ in range(trials):
        total = 12 * 1440 // 12
        die = rng.uniform(300, total - 600)
        last = max(t for t in range(0, int(die) + 1, INTERVAL))
        checks = waits(kind, total + 600, rng)
        c = next(c for c in checks if c > die and c - last > limit)
        delays.append(c - die)
    return {"mean_min": round(sum(delays) / len(delays), 1), "max_min": round(max(delays), 1)}


if __name__ == "__main__":
    seed = int(sys.argv[1])
    print(json.dumps({
        "seed": seed, "cron_star_25_gaps": cron_star_25_gaps(),
        "false_unhealthy": {f"{k}/limit{lim}": false_unhealthy(k, lim, seed) for k in ("busy", "idle") for lim in LIMITS},
        "detection_delay_min": {f"{k}/limit{lim}": detection_delay(k, lim, seed) for k in ("busy", "idle") for lim in LIMITS},
    }))
