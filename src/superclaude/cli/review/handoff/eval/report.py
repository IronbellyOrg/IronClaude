"""Paired statistics, the adoption rule and the public report of the /sc:handoff eval
(design section 8.5, MR section 7.7).

``write_report`` takes one record per run (``arm_id``, ``case_id``, ``repeat``, the
``kfr``, ``gates`` and ``invalid`` of its ``score.Score``, and the ``ratings`` of
``judge.rate``) and the call rows, whose ``config`` is ``handoff:<role>:<arm id>``. It
writes ``scores.json`` and ``report-public.md``. Only computed numbers and strings of a
checked shape reach those files, so no stream, case text or key can. Arms are listed by
id and never ranked.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from collections.abc import Iterable, Mapping, Sequence
from pathlib import Path
from statistics import fmean
from typing import Any

from superclaude.cli.review.decide.eval import stats
from superclaude.cli.review.handoff.eval import judge, score
from superclaude.cli.review.handoff.roles import Budget
from superclaude.cli.review.handoff.runstate import atomic_write

SCHEMA = "handoff-scores/1"
NOISE_ARM = "C0"
MIN_KFR = 0.85
MAX_INVALID_PERCENT = 20
ALLOWANCE_PERCENT = 80
SEED = 0  # of the bootstrap
# call role -> Budget field; judge calls measure the arm and are not part of it
ALLOWANCES = {"reader": "a_read", "chair": "a_write", "seat": "a_review"}
ADOPTABLE, NOT_ADOPTABLE, UNSERVABLE = "adoptable", "not adoptable", "unservable"
NOT_MEASURED = "not measured"  # too many of the runs were dropped
WITHIN_NOISE, ABOVE, BELOW = "within noise", "above C0", "below C0"
# the current panel's control: no two judges are allowed for it (coordinator, 2026-12-23)
UNRATED_ARM = "C1"
NO_PAIR = (
    "not rated: the current panel's five reviewer models leave no two judges of two "
    "model families"
)
NOTHING_RATED = "not rated: no item of its valid runs was put to the judges"


class ReportError(Exception):
    """A record the report refuses; the message never holds its value."""


def _shaped(value: Any, pattern: str, name: str) -> str:
    if not (isinstance(value, str) and re.fullmatch(pattern, value)):
        raise ReportError(f"a {name} does not have its expected shape")
    return value


def _p90(values: Sequence[float]) -> float:
    """Nearest rank."""
    return sorted(values)[(9 * len(values) + 9) // 10 - 1]


def _noise(control: Mapping[tuple[str, int], float]) -> float | None:
    """Repeat-to-repeat range of the control's mean KFR, over the cases that every
    repeat holds; None with fewer than two repeats."""
    by_repeat: dict[int, dict[str, float]] = {}
    for (case_id, repeat), kfr in control.items():
        by_repeat.setdefault(repeat, {})[case_id] = kfr
    if len(by_repeat) < 2:
        return None
    shared = set.intersection(*(set(kfrs) for kfrs in by_repeat.values()))
    if not shared:
        return None
    means = [fmean(kfrs[c] for c in shared) for kfrs in by_repeat.values()]
    return max(means) - min(means)


def _against(
    kfrs: Mapping[tuple[str, int], float],
    control: Mapping[tuple[str, int], float],
    noise: float | None,
) -> dict[str, Any] | None:
    """The paired comparison with the control, by (case, repeat)."""
    diffs = [kfrs[pair] - control[pair] for pair in sorted(kfrs.keys() & control)]
    if not diffs:
        return None
    delta = fmean(diffs)
    wins, losses = sum(d > 0 for d in diffs), sum(d < 0 for d in diffs)
    label = None
    if noise is not None:
        inside = delta == 0 or abs(delta) < noise
        label = WITHIN_NOISE if inside else ABOVE if delta > 0 else BELOW
    return {
        "pairs": len(diffs),
        "delta": delta,
        "delta_ci": stats.bootstrap(diffs, fmean, SEED),
        "wins": wins,
        "losses": losses,
        "sign_p": stats.sign_test(wins, losses),
        "label": label,
    }


def _arm(
    runs: Sequence[Mapping[str, Any]],
    valid: Sequence[Mapping[str, Any]],
    rows: Sequence[Mapping[str, Any]],
    all_rows: Sequence[Mapping[str, Any]],
    budget: Budget,
    planned: int | None,
) -> dict[str, Any]:
    gates = Counter(_shaped(g, "G[1-6]", "gate") for r in valid for g in r["gates"])
    broken = [bool(score.call_rules(row)) for row in rows]
    seconds: dict[str, list[float]] = {}
    for row, bad in zip(rows, broken):
        if not bad and row["seconds"] is not None:
            seconds.setdefault(row["role"], []).append(row["seconds"])
    p90 = {role: _p90(seconds[role]) for role in ALLOWANCES if role in seconds}
    kfrs = [r["kfr"] for r in valid]
    mean = fmean(kfrs) if kfrs else None
    failed = {
        "no valid run": not valid,
        "gate failure": bool(gates),
        "mean KFR": mean is not None and mean < MIN_KFR,
        "INVALID rate": sum(broken) * 100 > len(rows) * MAX_INVALID_PERCENT,
        "p90 seconds": any(
            p * 100 > getattr(budget, ALLOWANCES[role]) * ALLOWANCE_PERCENT
            for role, p in p90.items()
        ),
    }
    reasons = [name for name, bad in failed.items() if bad]
    models = {row["requested_model"] for row in rows}
    gone = score.unservable(r for r in all_rows if r["requested_model"] in models)
    support = judge.tally(v for r in valid for v in r.get("ratings", {}).values())
    # more than a fifth of the (case, repeat) pairs the stage plans have no valid
    # run: too few are left to judge or compare
    planned = planned or len({(r["case_id"], int(r["repeat"])) for r in runs})
    dropped = planned - len(valid)
    thin = dropped * 100 > planned * MAX_INVALID_PERCENT
    label = NOT_ADOPTABLE if reasons else ADOPTABLE
    if gone:
        label = f"{UNSERVABLE}, {NOT_MEASURED}" if thin else UNSERVABLE
    elif thin:
        label = NOT_MEASURED
    return {
        "label": label,
        "failed": reasons,
        "runs": len(valid),
        "invalid_runs": dropped,
        "calls": len(rows),
        "invalid_calls": sum(broken),
        "kfr_mean": mean,
        "kfr_ci": stats.bootstrap(kfrs, fmean, SEED),
        "gate_failures": dict(sorted(gates.items())),
        "gate_free_ci": stats.wilson(sum(not r["gates"] for r in valid), len(valid)),
        "p90_seconds": p90,
        "support": support
        | {"ci": stats.wilson(support["supported"], support["rated"])},
    }


REVIEWERS_FILE = "reviewers.md"


def write_reviewers(folder: Path, runs: Sequence[Mapping[str, Any]]) -> None:
    """Per combination, the facts its reviewers named between them, out of those the
    drafts lacked, over all cases. Facts only pointed at by line are counted apart.
    Only numbers, arm ids and model ids are written."""
    arms: dict[str, dict[str, Any]] = {}
    for run in runs:
        reviews = [r for r in run.get("reviews", ()) if "facts" in r]
        if not reviews:
            continue
        arm = arms.setdefault(
            _shaped(run["arm_id"], "[A-Za-z0-9-]{1,40}", "arm id"),
            {"missing": 0, "named": 0, "line": 0, "replies": 0, "no_block": 0,
             "seconds": 0.0, "tokens": 0, "invalid": 0, "cases": 0},
        )  # fmt: skip
        if run["invalid"]:
            arm["invalid"] += 1
            continue
        missing: set[tuple[int, str]] = set()
        named: set[tuple[int, str]] = set()
        lined: set[tuple[int, str]] = set()
        for review in reviews:
            facts, at = review["facts"], int(review["round"])
            missing |= {(at, m) for m in facts["missing"]}
            named |= {(at, m) for m in facts["named"]}
            lined |= {(at, m) for m in facts["line_only"]}
            arm["replies"] += 1
            arm["no_block"] += not facts["has_findings_block"]
            arm["seconds"] = max(arm["seconds"], review["seconds"] or 0.0)
            arm["tokens"] += review["input_tokens"]
        arm["cases"] += 1
        arm["missing"] += len(missing)
        arm["named"] += len(named)
        arm["line"] += len(lined - named)
    lines = [
        "# Reviewers: facts found and named",
        "",
        "Named: the fact is in a finding's claim, which is all the reviser sees. "
        "Line only: a finding points at its line without naming it.",
        "",
        "| Arm | Cases | Missing facts named | Line only | Replies without findings |"
        " Slowest reply (s) | Input tokens | Invalid runs |",
        "|---|---|---|---|---|---|---|---|",
    ]
    ranked = sorted(
        arms.items(), key=lambda a: (-a[1]["named"] / max(a[1]["missing"], 1), a[0])
    )
    for arm_id, a in ranked:
        lines.append(
            f"| {arm_id} | {a['cases']} | {a['named']} of {a['missing']} | {a['line']} | "
            f"{a['no_block']} of {a['replies']} | {a['seconds']:.0f} | {a['tokens']} | "
            f"{a['invalid']} |"
        )
    atomic_write(folder / REVIEWERS_FILE, "\n".join(lines) + "\n")


WRITERS_FILE = "writers.md"


def write_writers(folder: Path, runs: Sequence[Mapping[str, Any]]) -> None:
    """How much of its input file each writer call opened, per combination. Reported,
    never scored. Only numbers, arm ids and model ids are written."""
    arms: dict[tuple[str, str], list[float]] = {}
    for run in runs:
        for call in run.get("writer_opened", ()):
            key = (
                _shaped(run["arm_id"], "[A-Za-z0-9-]{1,40}", "arm id"),
                _shaped(call["model"], "[A-Za-z0-9.-]{1,60}", "model id"),
            )
            arms.setdefault(key, []).append(float(call["share"]))
    lines = [
        "# Writers: share of the input file opened",
        "",
        "The lines of the input a writer call got back from Read. Not scored.",
        "",
        "| Arm | Writer | Calls | Lowest | Mean |",
        "|---|---|---|---|---|",
    ]
    for (arm_id, model), shares in sorted(arms.items()):
        mean = sum(shares) / len(shares)
        lines.append(
            f"| {arm_id} | {model} | {len(shares)} | {min(shares):.2f} | {mean:.2f} |"
        )
    atomic_write(folder / WRITERS_FILE, "\n".join(lines) + "\n")


def _markdown(body: Mapping[str, Any]) -> str:
    def num(value: float | None) -> str:
        return "n/a" if value is None else f"{value:.3f}"

    def span(pair: tuple[float, float] | None) -> str:
        return "n/a" if pair is None else f"{num(pair[0])} to {num(pair[1])}"

    lines = [
        "# Handoff eval report",
        "",
        f"Freeze: {body['freeze_root']}",
        f"Cases: {', '.join(body['case_ids'])}",
        f"Repeat-to-repeat range of control {NOISE_ARM}: {num(body['noise_range'])}",
        f"Unservable models: {', '.join(body['unservable_models']) or 'none'}",
        "Served names counted as the requested model: "
        + ", ".join(f"{b} for {a}" for a, b in body["served_as"]),
        "",
        "| Arm | Label | Failed on | Valid runs | INVALID calls | Mean KFR (95%) |"
        " Gate failures | Against C0 | Judge support (unresolved, invalid) |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for arm_id, arm in body["arms"].items():
        gates = ", ".join(f"{g}: {n}" for g, n in arm["gate_failures"].items())
        against = arm["against_c0"]
        compared = (
            f"{against['delta']:+.3f}, {against['label'] or 'noise unknown'}"
            if against
            else "n/a"
        )
        support = arm["support"]
        judged = support.get("not_rated")
        if not judged:
            count = f"{support['supported']} of {support['rated']}"
            judged = (
                f"{count if support['rated'] else 'none rated'} "
                f"({support['unresolved']}, {support['invalid']})"
            )
        cells = [
            arm_id,
            arm["label"],
            ", ".join(arm["failed"]) or "-",
            f"{arm['runs']} of {arm['runs'] + arm['invalid_runs']}",
            f"{arm['invalid_calls']} of {arm['calls']}",
            f"{num(arm['kfr_mean'])} ({span(arm['kfr_ci'])})",
            gates or "none",
            compared,
            judged,
        ]
        lines.append(f"| {' | '.join(cells)} |")
    return "\n".join(lines) + "\n"


def write_report(
    study_dir: Path | str,
    runs: Iterable[Mapping[str, Any]],
    rows: Iterable[Mapping[str, Any]],
    *,
    budget: Budget,
    freeze_root: str,
    planned: int | None = None,
    screen: bool = False,
) -> dict[str, Any]:
    """Write ``scores.json`` and ``report-public.md``; return the body of the first."""
    rows = list(rows)
    by_arm: dict[str, list[Mapping[str, Any]]] = {}
    valid: dict[str, dict[tuple[str, int], Mapping[str, Any]]] = {}
    case_ids = set()
    for run in runs:
        arm_id = _shaped(run["arm_id"], "[A-Za-z0-9-]{1,40}", "arm id")
        case_id = _shaped(run["case_id"], "[a-z][0-9]{2}", "case id")
        case_ids.add(case_id)
        by_arm.setdefault(arm_id, []).append(run)
        good = valid.setdefault(arm_id, {})
        if run["kfr"] is None or run["invalid"]:
            continue
        if (pair := (case_id, int(run["repeat"]))) in good:
            raise ReportError("two valid runs for one (arm, case, repeat)")
        good[pair] = run
    kfrs = {
        a: {pair: r["kfr"] for pair, r in good.items()} for a, good in valid.items()
    }
    control = kfrs.get(NOISE_ARM, {})
    noise = _noise(control)
    arms = {}
    for arm_id in sorted(by_arm):
        own = [
            r
            for r in rows
            if r["role"] in ALLOWANCES and r["config"].split(":")[-1] == arm_id
        ]
        arms[arm_id] = _arm(
            by_arm[arm_id], list(valid[arm_id].values()), own, rows, budget, planned
        )
        if screen:  # a screen ranks; it adopts nothing
            arms[arm_id]["label"], arms[arm_id]["failed"] = "screen", []
        support = arms[arm_id]["support"]
        if arm_id == UNRATED_ARM:
            arms[arm_id]["support"] = {"not_rated": NO_PAIR}
        elif not (support["rated"] + support["unresolved"] + support["invalid"]):
            arms[arm_id]["support"] = {"not_rated": NOTHING_RATED}
        unranked = arm_id == NOISE_ARM or NOT_MEASURED in arms[arm_id]["label"]
        arms[arm_id]["against_c0"] = (
            None if unranked else _against(kfrs[arm_id], control, noise)
        )
    body = {
        "schema": SCHEMA,
        "freeze_root": _shaped(freeze_root, "[0-9a-f]{64}", "freeze root"),
        "case_ids": sorted(case_ids),
        "noise_range": noise,
        "served_as": [list(pair) for pair in score.SERVED_AS],
        "unservable_models": [
            _shaped(m, r"[A-Za-z0-9._-]{1,60}", "model id")
            for m in score.unservable(rows)
        ],
        "arms": arms,
    }
    study = Path(study_dir)
    atomic_write(study / "scores.json", json.dumps(body, indent=2) + "\n")
    atomic_write(study / "report-public.md", _markdown(body))
    return body
