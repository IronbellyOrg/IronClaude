#!/usr/bin/env python3
"""Finish the report after the run and check it (issue 1104).

Usage: uv run python -I .dev/issues/1104/research/finish.py [--write]

The runner, scorer and manifest are frozen, so nothing in them changes. The frozen
`verify` now refuses: the Review Panel and four Jev 10,000-issue cases are unfinished.
This file passes only when those are the sole problems and every generated file
(results.json, report.md, measurements.jsonl, figures.json) holds what the saved
records give now. --write builds those files first; without it nothing is changed.
The hand-written figures in addendum.md are not checked. It makes no model call.
"""

from __future__ import annotations

import contextlib
import hashlib
import importlib.util
import io
import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("issue1104_frozen_run", HERE / "run.py")
run = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = run
_spec.loader.exec_module(run)

MARK = "## Blockers\n"  # the addendum goes in front of the first generated section
EXPECTED = (
    "verify: records are missing: panel holdout (20)",
    "verify: records are missing: panel s1k (14)",
    "verify: records are unfinished: panel s0 (10)",
    "verify: records are unfinished: panel holdout (9)",
    "verify: records are unfinished: jev s10k (4)",
    # expected because of the addendum; report.md is checked exactly in `check` instead
    "verify: report.md differs from results.json and the manifest",
)
DECIDING = ("s0", "holdout", "s1k")
STRONG = ("Duplicate", "Overlap")
MISSED = "p1628-468"  # this study's one labelled hold-out pair that Jev missed


def full_report(ctx) -> str:
    text = run.render_report(
        run.read_json(ctx.research / "results.json"), run.manifest(ctx)
    )
    if text.count(MARK) != 1:
        raise run.Stop("the generated report has no single place for the addendum")
    addendum = (ctx.research / "addendum.md").read_text(encoding="utf-8").strip()
    return text.replace(MARK, f"{addendum}\n\n{MARK}", 1)


def load(records: Path, arm: str, set_name: str) -> dict[str, dict]:
    folder = records / arm / set_name
    return {p.stem: run.read_json(p) for p in sorted(folder.glob("*.json"))}


def model_input(attempt: dict) -> int:
    return sum(
        attempt["tokens"].get(n, 0) for n in ("input", "cache_write", "cache_read")
    )


def strong(attempt: dict) -> set[str]:
    """The issues this attempt ruled Overlap or Duplicate."""
    return {n for n, kind in attempt["rulings"].items() if kind in STRONG}


def measurements(records: Path) -> list[dict]:
    """One row per arm, set and pair: numbers and fixed words, never issue text."""
    rows = []
    for arm in run.ARM_NAMES:
        for set_name in run.SETS:
            for record in load(records, arm, set_name).values():
                last = record["attempts"][-1]
                done = record["status"] in run.FINISHED
                unfinished = [
                    a for a in record["attempts"] if a["status"] not in run.FINISHED
                ]
                rows.append({
                    "arm": arm, "set": set_name,
                    "new": record["new"], "target": record["existing"],
                    "status": record["status"], "attempts": len(record["attempts"]),
                    "found": last["found"] if done else None,
                    "target_kind": last["target_kind"] if done else None,
                    "flagged": len(last["flagged"]) if done else None,
                    "seconds": {k: round(v, 3) for k, v in last["seconds"].items()},
                    "tokens": last["tokens"] if done else None,
                    "jev_tokens": last.get("jev_tokens") if done else None,
                    "jev_score": last.get("jev_target", {}).get("score"),
                    "unfinished_model_input": sum(map(model_input, unfinished)),
                    "unfinished_model_output": sum(a["tokens"].get("output", 0) for a in unfinished),
                })  # fmt: skip
    return rows


def figures(ctx, records: Path) -> dict:
    """Every number the addendum quotes that report.md does not already hold."""
    conf = run.manifest(ctx)
    threshold = conf["calibration"]["threshold"]
    names = list(conf["settings"]["jev_questions"])
    final = {
        (arm, s): {k: r["attempts"][-1] for k, r in load(records, arm, s).items() if r["status"] == "ok"}
        for arm in run.ARM_NAMES
        for s in run.SETS
    }  # fmt: skip
    out: dict = {"threshold": threshold, "arms": {}, "shortlist": {}, "jev": {}}

    for arm in ("baseline", "wordrank", "jev"):
        every = [a for s in DECIDING for a in final[arm, s].values()]
        out["arms"][arm] = {
            "model_input": sum(map(model_input, every)),
            "jev_input": sum(a.get("jev_tokens", {}).get("input", 0) for a in every),
            "median_first_step_seconds": {
                s: round(statistics.median(a["seconds"]["screen"] for a in final[arm, s].values()), 1)
                for s in DECIDING
            },
            "median_issues_to_second_step": {
                s: statistics.median(len(a["flagged"]) for a in final[arm, s].values())
                for s in DECIDING
            },
        }  # fmt: skip

    for set_name in DECIDING:
        c = dict.fromkeys(
            ("today", "jev_list", "word_list", "jev_ruled", "word_ruled", "only_jev"), 0
        )
        outside = []
        for key, base in final["baseline", set_name].items():
            today, jev, word = (
                strong(base),
                final["jev", set_name][key],
                final["wordrank", set_name][key],
            )
            listed = {str(n) for n in jev["flagged"]}
            words = {str(n) for n in word["flagged"]}
            c["today"] += len(today)
            c["jev_list"] += len(today & listed)
            c["word_list"] += len(today & words)
            c["jev_ruled"] += len(today & strong(jev))
            c["word_ruled"] += len(today & strong(word))
            c["only_jev"] += len(strong(jev) - today)
            outside += [
                {"pair": key, "issue": int(n), "filler": int(n) >= 1_000_000,
                 "jev_highest": max(jev["jev_probabilities"][n])}
                for n in sorted(today - listed)
            ]  # fmt: skip
        out["shortlist"][set_name] = {**c, "outside_jev_list": outside}

    # today's check against itself: s0 and s1k hold the same pairs among other issues
    agree = {"both": 0, "only_s0": 0, "only_s1k": 0}
    for key, first in final["baseline", "s0"].items():
        a, b = (
            {n for n in strong(x) if int(n) < 1_000_000}  # not the filler issues
            for x in (first, final["baseline", "s1k"][key])
        )
        agree["both"] += len(a & b)
        agree["only_s0"] += len(a - b)
        agree["only_s1k"] += len(b - a)
    out["today_run_twice"] = agree

    miss = final["jev", "holdout"][MISSED]
    out["jev"]["missed_pair"] = {
        **miss["jev_target"],
        "probabilities": dict(
            zip(names, miss["jev_probabilities"][MISSED.rsplit("-", 1)[1]])
        ),
        "todays_ruling": final["baseline", "holdout"][MISSED]["target_kind"],
    }

    stricter = {}
    for limit in (threshold, 0.35):
        held, size, targets = 0, [], 0
        for key, jev in final["jev", "holdout"].items():
            today = strong(final["baseline", "holdout"][key])
            held += sum(max(jev["jev_probabilities"][n]) >= limit for n in today)
            size.append(sum(max(v) >= limit for v in jev["jev_probabilities"].values()))
            targets += jev["jev_target"]["score"] >= limit
        stricter[str(limit)] = {
            "held": held,
            "median_list": statistics.median(size),
            "targets": targets,
        }
    out["jev"]["stricter_limit_holdout"] = stricter

    # one question first: the other three are asked only when the first reaches `gate`
    targets = {
        s: [r["attempts"][-1]["jev_probabilities"][str(r["existing"])]
            for r in load(records, "jev", s).values()]
        for s in DECIDING
    }  # fmt: skip
    asked = [
        q for s in DECIDING for a in final["jev", s].values()
        for q in a["jev_probabilities"].values()
    ]  # fmt: skip
    one_first = {}
    for gate in (threshold, 0.05):
        for i, name in enumerate(names):
            hit = sum(q[i] >= gate for q in asked) / len(asked)
            one_first[f"{name} at {gate}"] = {
                "jev_tokens_share_of_today": round((1 + 3 * hit) / 4, 2),
                "targets_kept": {
                    s: sum(q[i] >= gate and max(q) >= threshold for q in found)
                    for s, found in targets.items()
                },
            }
    out["jev"]["one_question_first"] = one_first

    word_then = {}
    for s in run.SETS:
        words = load(records, "wordrank", s)
        jevs = {k: r for k, r in load(records, "jev", s).items() if r["status"] == "ok"}
        word_then[s] = [
            sum(
                words[k]["attempts"][-1]["retention"]["union"]
                and r["attempts"][-1]["jev_target"]["score"] >= threshold
                for k, r in jevs.items()
            ),
            len(jevs),
        ]  # fmt: skip
    out["jev"]["word_filter_then_jev_targets_kept"] = word_then

    size, single = {}, {}
    index_line = run.fetch_module(ctx).index_line
    for s in ("s0", "s1k"):
        pool = {r["number"]: r for r in run.read_json(run.pool_path(ctx, s))}
        now = lean = alone = 0
        for folder in run.case_pairs(ctx, s):
            case = run.read_json(folder / "case.json")
            text = (folder / "description.md").read_text(encoding="utf-8")
            lines = sorted((n, index_line(pool[n])) for n in case["numbers"])
            for batch in run.jev_batches(conf, text, lines):
                state, questions = run.jev_request(conf, text, batch)
                now += len(json.dumps([state, questions]))
                shared = {
                    **state,
                    "existing_issues": {f"i{n}": line for n, line in batch},
                }
                short = {
                    qid: {**q, "instructions": q["instructions"]["question"].replace(
                        "`existing_issue`", f"`existing_issues.{qid.split('_')[0]}`")}
                    for qid, q in questions.items()
                }  # fmt: skip
                lean += len(json.dumps([shared, short]))
                only = {
                    q: v for q, v in questions.items() if q.endswith("_shared_work")
                }
                alone += len(json.dumps([state, only]))
        size[s] = round(lean / now, 2)
        single[s] = round(alone / now, 3)
    out["jev"]["lines_once_share_of_today_by_characters"] = size
    out["jev"]["shared_work_alone_share_of_today_by_characters"] = single

    everything = [
        a
        for s in run.SETS
        for r in load(records, "jev", s).values()
        for a in r["attempts"]
    ]
    out["jev"]["input_all_records"] = sum(
        a.get("jev_tokens", {}).get("input", 0) for a in everything
    )
    out["jev"]["input_per_check"] = {
        s: round(
            statistics.mean(a["jev_tokens"]["input"] for a in final["jev", s].values())
        )
        for s in run.SETS
    }

    out["jev"]["targets_kept_at_stricter_limit"] = {
        s: [sum(a["jev_target"]["score"] >= 0.35 for a in final["jev", s].values()),
            len(final["jev", s])]
        for s in run.SETS
    }  # fmt: skip
    out["jev"]["pair_runs_with_a_shorter_list_than_today"] = sum(
        len(a["flagged"]) < len(final["baseline", s][key]["flagged"])
        for s in DECIDING
        for key, a in final["jev", s].items()
    )

    # projected, not measured: the report's own fit for the second step
    fit = run.load_module(ctx.research / "score.py")
    kept = statistics.median(len(a["flagged"]) for a in final["jev", "s10k"].values())
    at_1000 = {
        arm: round(statistics.mean(map(model_input, final[arm, "s1k"].values())))
        for arm in ("jev", "wordrank")
    }
    out["projected_not_measured"] = {
        "jev_second_step_model_input_at_10000": round(
            kept / fit.FLAGGED_PER_JUDGE * fit.JUDGE_INPUT
        ),
        "panel_model_input_at_1000_low_high": [
            row["input_total"] * conf["panel_seats"]
            for row in fit.projection(None)
            if row["issues"] == 1000
        ],
        "measured_model_input_per_check_at_1000": at_1000,
    }

    done = [k for k in final["panel", "s0"]]
    out["panel"] = {
        "finished_s0_pairs": len(done),
        "panel_model_input": round(
            statistics.mean(model_input(final["panel", "s0"][k]) for k in done)
        ),
        "today_same_pairs": round(
            statistics.mean(model_input(final["baseline", "s0"][k]) for k in done)
        ),
    }
    lost = [
        a
        for s in run.SETS
        for r in load(records, "panel", s).values()
        for a in r["attempts"]
        if a["status"] not in run.FINISHED
    ]
    out["panel"]["unfinished_attempts"] = len(lost)
    out["panel"]["unfinished_model_input"] = sum(map(model_input, lost))
    out["panel"]["unfinished_model_output"] = sum(
        a["tokens"].get("output", 0) for a in lost
    )
    return out


def unexpected(lines: list[str]) -> list[str]:
    """What differs from the problems this run is known to have."""
    extra = [line for line in lines if line not in EXPECTED]
    return extra + [
        f"expected but absent: {line}" for line in EXPECTED if line not in lines
    ]


def stale(folder: Path, fresh: dict[str, str]) -> list[str]:
    """The generated files that do not hold what the records give now."""
    return [
        f"{name} differs from the saved records"
        for name, text in fresh.items()
        if not (folder / name).is_file()
        or (folder / name).read_text(encoding="utf-8") != text
    ]


def check(ctx, fresh: dict[str, str]) -> int:
    """Read the files as they are and change none."""
    said = io.StringIO()
    with contextlib.redirect_stdout(said):
        run.cmd_verify(ctx, None)  # results.json against the records, leaks, secrets
    problems = unexpected(said.getvalue().splitlines())
    problems += stale(ctx.research, {**fresh, "report.md": full_report(ctx)})
    digest = hashlib.sha256((ctx.research / "results.json").read_bytes()).hexdigest()
    if digest not in (ctx.research / "addendum.md").read_text(encoding="utf-8"):
        problems.append("addendum.md does not name this results.json")
    for problem in problems:
        print(f"finish: {problem}")
    if not problems:
        print("finish: ok (unfinished, by decision: panel, 4 Jev cases at 10,000)")
    return 1 if problems else 0


def main(argv: list[str]) -> int:
    ctx = run.default_ctx()
    write = argv == ["--write"]
    if argv and not write:
        print("usage: finish.py [--write]")
        return 2
    try:
        freeze = run.check_freeze(ctx, installed=False)
        records = ctx.data / "records" / freeze["id"]
        if write:
            run.cmd_score(ctx, None)
        rows = "".join(json.dumps(r) + "\n" for r in measurements(records))
        fresh = {
            "measurements.jsonl": rows,
            "figures.json": json.dumps(figures(ctx, records), indent=1) + "\n",
        }
        if write:
            fresh_files = {**fresh, "report.md": full_report(ctx)}
            for name, text in fresh_files.items():
                (ctx.research / name).write_text(text, encoding="utf-8")
        return check(ctx, fresh)
    except run.Stop as stop:
        print(f"stopped: {stop}")
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
