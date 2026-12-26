"""Scoring of run records and Stage P of the /sc:handoff eval (design section 8.5,
MR section 7.5).

``score_run`` fills the score of one record with the frozen scorer; the caller has run
``freeze.verify_study`` first. ``collect`` takes runs made by the real command in a
gateway session, scores them and applies the carry-over rule. Those runs carry
``identity_source: unknown``, so no model is ranked.
"""

from __future__ import annotations

import hashlib
import json
import math
import secrets
from collections.abc import Iterable, Mapping, Sequence
from pathlib import Path
from statistics import fmean
from typing import Any

from superclaude.cli.review.handoff import accept as accept_mod
from superclaude.cli.review.handoff.eval import score
from superclaude.cli.review.handoff.eval.report import MAX_INVALID_PERCENT
from superclaude.cli.review.handoff.runstate import atomic_write, load

MAX_DROP = 0.05
STAGE_P_FILE = "stage-p"
REPEATS = 2  # Stage P runs each M case twice (MR section 7.5)


class StagePError(Exception):
    """A run that cannot be collected."""


def records(private: Path, stage: str = "") -> list[tuple[Path, dict[str, Any]]]:
    """Every ``runs/<label>/result.json``, of one stage when ``stage`` is given."""
    found = (
        (path, json.loads(path.read_text(encoding="utf-8")))
        for path in sorted(Path(private).glob("runs/*/result.json"))
    )
    return [(p, r) for p, r in found if not stage or r["stage"] == stage]


def score_run(record: dict[str, Any], private: Path) -> dict[str, Any]:
    """``record`` with ``kfr`` and ``gates`` filled; an INVALID run keeps them empty.
    Every scoring rule is in ``score.py``, which the freeze compares."""
    if record["invalid"]:
        return record | {"scored": True}
    key_path = Path(private) / "cases" / record["case_id"] / "key.json"
    result = score.score_record(record, key_path)
    return record | {
        "scored": True,
        "kfr": result.kfr,
        "gates": list(result.gates),
        "invalid": list(result.invalid),
    }


# ---- Stage P ------------------------------------------------------------------


def carried_over(p_mean: float, c_mean: float, gate_failures: int) -> bool:
    """MR section 7.5: at most 0.05 below Stage C on the same cases, and no gate."""
    return gate_failures == 0 and p_mean >= c_mean - MAX_DROP - 1e-9


def _record(
    entry: Mapping[str, Any], arm: Mapping[str, Any], private: Path
) -> dict[str, Any]:
    """The record of one run of the real command."""
    run_dir = Path(entry["run_dir"])
    state = load(run_dir)
    case_id = entry["case_id"]
    log = private / "cases" / case_id / "log.jsonl"
    if (
        state.source.get("covered_sha256")
        != hashlib.sha256(log.read_bytes()).hexdigest()
    ):
        raise StagePError(f"a run of arm {arm['arm_id']} did not read case {case_id}")
    document = None
    if state.state == "published":
        document = state.out
        if (
            hashlib.sha256(Path(document).read_bytes()).hexdigest()
            != state.output_sha256
        ):
            raise StagePError(f"the output of a {case_id} run was overwritten")
    elif state.state not in ("degraded", "failed"):
        raise StagePError(f"a run of case {case_id} is not finished")
    reviewers = [[r["requested_model"] for r in n["reviewers"]] for n in state.rounds]
    # a panel arm whose seats were not the ones that reviewed was not run at all
    other = (
        arm["models"] and reviewers and sorted(reviewers[0]) != sorted(arm["models"])
    )
    started = accept_mod.parse_stamp(state.started_at)
    closed = [accept_mod.parse_stamp(a.get("closed_at")) for a in state.attempts]
    return {
        "stage": "P",
        "identity_source": "unknown",
        "arm_id": arm["arm_id"],
        "case_id": case_id,
        "repeat": int(entry["repeat"]),
        "label": secrets.token_hex(6),
        "reviewers": reviewers,
        "invalid": ["arm-mismatch"] if other else [],
        "kfr": None,
        "gates": [],
        "run_dir": str(run_dir),
        "document": document,
        "mode": "final",
        "chunks": [
            {k: c[k] for k in ("id", "ln_start", "ln_end", "state")}
            for c in state.chunks
        ],
        "skeleton": state.skeleton,
        "wall_s": max(
            ((t - started).total_seconds() for t in closed if t and started),
            default=None,
        ),
    }


def _p90(values: Sequence[float]) -> float:
    """Nearest rank."""
    return sorted(values)[math.ceil(0.9 * len(values)) - 1]


def collect(
    study_dir: Path,
    private: Path,
    entries: Iterable[Mapping[str, Any]],
    arms: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    """Collect and score the ``entries`` (``arm_id``, ``case_id``, ``repeat``,
    ``run_dir``), then write ``stage-p.json`` and ``stage-p.md``. A run of an L case
    is only timed. Needs the Stage C scores of ``scores.json``."""
    study, private = Path(study_dir), Path(private)
    by_id = {a["arm_id"]: a for a in arms}
    scores = study / "scores.json"
    if not scores.exists():
        raise StagePError("run `eval report` for Stage C first")
    labels = {
        a: v["label"]
        for a, v in json.loads(scores.read_text(encoding="utf-8"))["arms"].items()
    }
    # a valid run holds its (arm, case, repeat); an INVALID one only its own run folder,
    # so that a good rerun of the same pair is still taken
    held = {
        (r["arm_id"], r["case_id"], r["repeat"], r["run_dir"] if r["invalid"] else None)
        for _, r in records(private, "P")
    }
    skipped = set()
    for entry in entries:
        arm = by_id.get(entry["arm_id"])
        if arm is None:
            raise StagePError("no such arm in arms.json")
        if arm.get("stage_p") is False:
            skipped.add(arm["arm_id"])
            continue
        pair = (arm["arm_id"], entry["case_id"], int(entry["repeat"]))
        if held & {(*pair, None), (*pair, str(Path(entry["run_dir"])))}:
            continue
        record = score_run(_record(entry, arm, private), private)
        folder = private / "runs" / record["label"]
        atomic_write(folder / "result.json", json.dumps(record, indent=2) + "\n")

    stage_c = [r for _, r in records(private, "C") if r.get("kfr") is not None]
    stage_p = [r for _, r in records(private, "P")]
    seconds: dict[str, list[float]] = {}
    for record in stage_p:
        for row in accept_mod.read_rows(Path(record["run_dir"])):
            if row["seconds"] is not None:
                seconds.setdefault(row["role"], []).append(row["seconds"])
    results = {}
    for arm_id in sorted({r["arm_id"] for r in stage_p}):
        own = [
            r
            for r in stage_p
            if r["arm_id"] == arm_id
            and r["kfr"] is not None
            and not r["case_id"].startswith("l")
        ]
        cases = {r["case_id"] for r in own}
        before = [
            r["kfr"] for r in stage_c if r["arm_id"] == arm_id and r["case_id"] in cases
        ]
        p_mean = fmean(r["kfr"] for r in own) if own else None
        c_mean = fmean(before) if before else None
        failures = sum(bool(r["gates"]) for r in own)
        carried = bool(own and before) and carried_over(p_mean, c_mean, failures)
        # runs that were not passed in (a failed reviewer, kept by hand) count too
        cases_m = len(list((private / "cases").glob("m[0-9][0-9]")))
        dropped = cases_m * REPEATS - len(
            {(r["case_id"], r["repeat"]) for r in own if not r["invalid"]}
        )
        measured = dropped * 100 <= cases_m * REPEATS * MAX_INVALID_PERCENT
        results[arm_id] = {
            "runs": len(own),
            "invalid_runs": sum(
                bool(r["invalid"]) for r in stage_p if r["arm_id"] == arm_id
            ),
            "dropped_runs": dropped,
            "measured": measured,
            "p_mean": p_mean,
            "c_mean": c_mean,
            "gate_failures": failures,
            "carried_over": carried,
            "adopted": measured and carried and labels.get(arm_id) == "adoptable",
        }
    body = {
        "identity_source": "unknown",
        "arms": results,
        "skipped": sorted(skipped),
        "p90_seconds": {role: _p90(values) for role, values in seconds.items()},
        "l_case_seconds": [
            r["wall_s"] for r in stage_p if r["case_id"].startswith("l")
        ],
    }
    atomic_write(study / f"{STAGE_P_FILE}.json", json.dumps(body, indent=2) + "\n")
    atomic_write(study / f"{STAGE_P_FILE}.md", _markdown(body))
    return body


def _markdown(body: Mapping[str, Any]) -> str:
    lines = ["# Handoff eval, Stage P", "", "Identity source: unknown. No ranking.", ""]
    for arm_id, arm in body["arms"].items():
        if not arm["measured"]:
            said = f"not measured ({arm['dropped_runs']} planned runs dropped)"
        elif not arm["carried_over"]:
            said = "the result did not carry over; nothing is adopted"
        elif arm["adopted"]:
            said = "carried over; adopted"
        else:
            said = "carried over; not adopted (not adoptable at Stage C)"
        lines.append(
            f"- {arm_id}: {said} (Stage P mean KFR {arm['p_mean']}, Stage C "
            f"{arm['c_mean']}, {arm['gate_failures']} runs with a gate failure)"
        )
    lines += [
        "",
        f"Skipped (stage_p is false): {', '.join(body['skipped']) or 'none'}",
        f"p90 seconds per role: {body['p90_seconds']}",
        f"L case seconds: {body['l_case_seconds']}",
    ]
    return "\n".join(lines) + "\n"
