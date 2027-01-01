"""Score formulas, the decision ladder, the scores files and the score-time guards (CORE layer).

Requirements: section 8 (FR-A-070 to FR-A-079, FR-A-078 the file), FR-A-056 and FR-A-057
(stability, valid cases), FR-A-084 and FR-A-085 (score once, pilot), FR-A-102 and FR-A-105
(interrupted, pending and running calls block scoring), RV-10 (the guards live here).
Standard library plus its sibling modules `calls`, `cases`, `judge`, `leak` and `stats`.

Public entry (called by `runner.score_main`, which runs `verify` first):

    score_study(study_dir, manifest_freeze_root, *, calibration_passed, isolation_ok,
                public_dir=None, plan=None, arm_ids=None, extra_comparisons=(), now=None)

Guards, in order, before any key file is opened: private-root check, `assert_not_scored`
(`E-ALREADY-SCORED`), the run-state file (`E-NO-RUN-STATE`; a call pending or running, or a
unit whose latest attempt is interrupted, gives `E-CALLS-OPEN`), and the `freeze_root` of the
run-state file and of every `eval/complete.json` and `verdict.json` (`E-FREEZE-ROOT`).
Every guard exits 1.

Study files read (private root, layout of requirements section 6.3):

- `study.json`: `study_id`, `repeats` (default 3), `pilot` (default false), `E` (optional).
- `cases/<id>.public.json`, `keys/<id>.key.json` (keys opened only by `load_inputs`).
- `runs/<arm>/<case>/run-<i>/out/result.json` (a `decide-result/1` file; row 0 is read),
  `out/models.jsonl` and `seats/*/out/models.jsonl` (rows of `calls.read_calls`) and
  `eval/complete.json` (carries `freeze_root`).
- `judgments/<case>/<pair_key>/<judge>-<order>/verdict.json`: `freeze_root` and `verdict`,
  the verdict in option ids (`o2`, `equal`, `insufficient_evidence`, `unjudged`); optional
  `decisive_factor` and `reason`. The directory name `<judge>-<order>` is split at its last
  dash. Each judge needs two order folders per pair; a missing one counts as `unjudged`.
- `run-state.json` (see `calls.py`), `arms.json` (optional), `analysis-plan.md` (optional).

Written: `scores/scores-private.json` in the study folder (everything the report needs,
including case text-free ids, the arms' rationales and the judges' reasons) and
`scores/scores.json` in `public_dir` (default: the study folder), schema
`decide-eval-scores/2`, opaque case ids only. A pilot study (`study.json` `pilot: true`)
writes `pilot-scores.json` and `pilot-scores-private.json` instead (FR-A-085).

Output is deterministic: same inputs and same `now` give the same bytes; `scored_at` is the
only field that changes with the clock.

Interpretations where the requirements are open (each is also listed in the task report):

- k+ and k- count COMPARABLE cases only; every non-comparable case enters only through the
  worst-case sensitivity (FR-A-076).
- n in `ceil(0.9 n)` is the number of study cases.
- A case with no call of known outcome has no Q value and is left out of the mean; the
  unknown bounds still count all its calls.
- A failed row never "agrees" for stability: a case with a failed valid repeat is not
  all-agree.
- UNINFORMATIVE replaces NOT SHOWN WORSE and LEANS WORSE only (FR-A-077 text).
- `substitution_rate` is INVALID calls over all call entries of the arm; `timeouts` counts
  evidence rows whose `outcome` is `timeout`.
"""

from __future__ import annotations

import json
import math
import os
import re
import sys
from collections.abc import Iterable, Mapping, Sequence
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path
from typing import Any, NoReturn

from superclaude.cli.review.decide.eval import calls, cases, judge, leak, stats

SCORES_SCHEMA = "decide-eval-scores/2"
PRIVATE_SCHEMA = "decide-eval-scores-private/1"
NOT_EQUIVALENCE_LINE = "Not an equivalence result; offloading is the owner's call."
COVERAGE_LINE = "This outcome covers models served as requested"
OUTCOMES = (
    "BETTER",
    "WORSE",
    "NOT SHOWN WORSE",
    "LEANS WORSE",
    "NO VERDICT",
    "UNINFORMATIVE",
    "REFERENCE ONLY",  # an arm that gets no offload outcome (FR-A-047)
)
CALL_OUTCOMES = ("agree", "better", "worse", "equal", "unknown", "failed")
_SUCCESS = ("agree", "better", "equal")
_FAILURE = ("worse", "failed")

# Real arm ids (requirements section 5.2; A0 to A4 are labels in reports only).
BASELINE_ARM = "v0-t1b"
STAND_IN_ARM = "v0-t3"
REFERENCE_ARM = "panel-wonsol"
# FR-A-079: (y, x, role, reading). Every other comparison is exploratory.
PRE_REGISTERED: tuple[tuple[str, str, str, str | None], ...] = (
    ("panel-small3", BASELINE_ARM, "primary", None),
    ("panel-small2", BASELINE_ARM, "secondary", None),
    ("panel-small3", STAND_IN_ARM, "secondary", None),
    ("panel-small2", STAND_IN_ARM, "secondary", None),
    (
        STAND_IN_ARM,
        BASELINE_ARM,
        "secondary",
        "panel-vs-model",
    ),  # read beside A3 against A0
)

PLAN_DEFAULTS: dict[str, Any] = {
    "bootstrap_seed": None,  # required: frozen in analysis-plan.md
    "bootstrap_n": 10000,
    "comparable_fraction": 0.9,  # FR-A-076
    "unresolved_max": 0.10,  # FR-A-076
    "equal_share_max": 0.5,  # FR-A-077
    "min_valid_repeats": 2,  # FR-A-057
    "min_comparable_pairs": 2,  # FR-A-076
    "per_repeat_min_differing": 10,  # FR-A-073
    "stability_range_flag": 0.20,  # FR-A-056
}


# ---------------------------------------------------------------- exits and small helpers


def _die(code: str, message: str) -> NoReturn:
    print(f"{code}: {message}", file=sys.stderr)
    sys.exit(1)


def _r(value: float | None) -> float | None:
    return None if value is None else round(value, 6)


def _interval(pair: tuple[float, float] | None) -> tuple[float | None, float | None]:
    return (None, None) if pair is None else (_r(pair[0]), _r(pair[1]))


def _mean(values: Sequence[float]) -> float | None:
    return math.fsum(values) / len(values) if values else None


def _mean_fn(values: list[float]) -> float:
    return math.fsum(values) / len(values)


def _frac(value: Any) -> Fraction:
    return Fraction(str(value))


def _write_json(path: Path, obj: Any) -> None:
    text = json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    cases.write_text(path, text, mode=0o600)


def _read_json(path: Path, code: str) -> Any:
    try:
        return cases.loads_strict(path.read_text(encoding="utf-8"))
    except (OSError, cases.CaseError) as exc:
        _die(code, f"cannot read {path.name}: {exc}")


# ---------------------------------------------------------------- outcome texts


def outcome_text(outcome: str) -> str:
    """An outcome with the line that must always accompany it (FR-A-075)."""
    if outcome not in OUTCOMES:
        raise ValueError(f"not an outcome: {outcome}")
    return f"{outcome}. {NOT_EQUIVALENCE_LINE}"


def comparison_lines(comp: Mapping[str, Any]) -> list[str]:
    """The interval and minimum-split lines of FR-A-075, then the outcome with its notes."""
    total = comp["k_plus"] + comp["k_minus"]
    if comp["cp_lo"] is None:
        interval = "95 percent Clopper-Pearson interval for k+/(k+ + k-): not defined (k+ + k- = 0)"
    else:
        interval = (
            "95 percent Clopper-Pearson interval for k+/(k+ + k-): "
            f"{comp['cp_lo']:.3f} to {comp['cp_hi']:.3f}"
        )
    split = comp["min_split"]
    if split is None:
        floor = f"Smallest split that would reach p < 0.05 at k+ + k- = {total}: none (no split reaches it)"
    else:
        floor = f"Smallest split that would reach p < 0.05 at k+ + k- = {total}: {split[0]} to {split[1]}"
    return [interval, floor, outcome_text(comp["outcome"]), COVERAGE_LINE]


# ---------------------------------------------------------------- analysis plan


def load_plan(path: str | os.PathLike[str]) -> dict[str, Any]:
    """The thresholds and the bootstrap seed of `analysis-plan.md`: lines `key: value` (or
    `key = value`, with optional list marks and backticks) for the keys of `PLAN_DEFAULTS`;
    the first line for a key wins. Missing keys take the defaults; `bootstrap_seed` has none."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError as exc:
        _die("E-NO-PLAN", f"cannot read the analysis plan: {exc}")
    plan = dict(PLAN_DEFAULTS)
    for key in PLAN_DEFAULTS:
        match = re.search(
            rf"(?m)^[\s>*+-]*`?{key}`?\s*[:=]\s*`?(-?\d+(?:\.\d+)?)`?", text
        )
        if match:
            number = float(match[1])
            plan[key] = (
                int(number) if number.is_integer() and "." not in match[1] else number
            )
    return plan


def _resolve_plan(study: Path, plan: Mapping[str, Any] | None) -> dict[str, Any]:
    merged = dict(PLAN_DEFAULTS)
    if plan is None:
        merged = load_plan(study / "analysis-plan.md")
    else:
        merged.update(plan)
    if not isinstance(merged.get("bootstrap_seed"), int):
        _die("E-NO-PLAN", "the analysis plan names no integer bootstrap_seed")
    return merged


# ---------------------------------------------------------------- score-time guards (RV-10)


def _score_files(
    study: Path, public_dir: Path | None, pilot: bool
) -> tuple[Path, Path]:
    """(public scores file, private scores file) of a study."""
    prefix = "pilot-" if pilot else ""
    public = (public_dir or study) / "scores" / f"{prefix}scores.json"
    private = study / "scores" / f"{prefix}scores-private.json"
    return public, private


SCORING_MARKER = "scoring-in-progress"


def assert_not_scored(
    study_dir: str | os.PathLike[str], public_dir: str | os.PathLike[str] | None = None
) -> None:
    """Exit 1 with `E-ALREADY-SCORED` when a scores file of either kind already exists (FR-A-084).

    `scores.json` is written once; a change means a new study, never a second score.
    """
    study = Path(study_dir)
    pub = Path(public_dir) if public_dir is not None else None
    marker = study / SCORING_MARKER
    # the marker outlives only a stop between the two writes: then the private file may be
    # written again, but never a public one
    stopped = marker.is_file() and not Path(marker.read_text(encoding="utf-8")).exists()
    for pilot in (False, True):
        public, private = _score_files(study, pub, pilot)
        for path in (public, private):
            if path.exists() and not (stopped and path == private):
                _die(
                    "E-ALREADY-SCORED",
                    f"{path.name} already exists; a change needs a new study id",
                )


def assert_no_open_calls(
    study_dir: str | os.PathLike[str], manifest_freeze_root: str
) -> dict[str, Any]:
    """Read `run-state.json` and refuse (exit 1) when it is missing or invalid (`E-NO-RUN-STATE`,
    `E-RUN-STATE`), carries another `freeze_root` (`E-FREEZE-ROOT`), or holds a call that is
    pending or running or interrupted (`E-CALLS-OPEN`, FR-A-105). Returns the run state."""
    try:
        state = calls.read_run_state(Path(study_dir) / calls.RUN_STATE_FILE)
    except calls.CallsError as exc:
        _die(exc.code, str(exc))
    if state["freeze_root"] != manifest_freeze_root:
        _die(
            "E-FREEZE-ROOT",
            f"{calls.RUN_STATE_FILE} has a different freeze_root than the manifest",
        )
    blocked = calls.blocking_calls(state)
    if blocked:
        names = ", ".join(sorted(f"{e['call_id']} ({e['state']})" for e in blocked)[:5])
        _die(
            "E-CALLS-OPEN",
            f"{len(blocked)} call(s) pending, running or interrupted: {names}",
        )
    return state


def check_freeze_roots(
    study_dir: str | os.PathLike[str], manifest_freeze_root: str
) -> None:
    """Exit 1 with `E-FREEZE-ROOT` when any `eval/complete.json` under `runs/` or any
    `verdict.json` under `judgments/` is unreadable or has another `freeze_root` (FR-A-083)."""
    study = Path(study_dir)
    bad: list[str] = []
    for pattern in ("runs/**/eval/complete.json", "judgments/**/verdict.json"):
        for path in sorted(study.glob(pattern)):
            try:
                obj = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                obj = None
            if not (
                isinstance(obj, dict) and obj.get("freeze_root") == manifest_freeze_root
            ):
                bad.append(path.relative_to(study).as_posix())
    if bad:
        _die(
            "E-FREEZE-ROOT",
            f"{len(bad)} file(s) with a missing or different freeze_root: {bad[0]}",
        )


# ---------------------------------------------------------------- inputs


def load_inputs(
    study: Path,
) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    """(public case by id, key by id). Key opener: scoring is the one stage that reads the
    owner's answers, and only after the guards have passed."""
    try:
        publics = {c["case_id"]: c for c in cases.load_public_dir(study / "cases")}
        keys = leak.load_study_keys(study)
    except cases.CaseError as exc:
        _die(exc.code, str(exc))
    if not publics or set(publics) != set(keys):
        _die("E-CASES", "the case files and the key files do not name the same cases")
    for cid, key in keys.items():
        ids = {o["id"] for o in publics[cid]["decision"]["options"]}
        if key["human_option_id"] not in ids:
            _die("E-CASES", f"{cid}: the owner's option is not one of the case options")
    return publics, keys


def _arm_ids(study: Path, arm_ids: Sequence[str] | None) -> list[str]:
    if arm_ids:
        return list(arm_ids)
    arms_file = study / "arms.json"
    if arms_file.is_file():
        obj = _read_json(arms_file, "E-ARMS")
        items = obj.get("arms") if isinstance(obj, dict) else obj
        return [a["arm_id"] for a in items]
    runs = study / "runs"
    return sorted(p.name for p in runs.iterdir() if p.is_dir()) if runs.is_dir() else []


def load_verdicts(study: Path) -> dict[tuple[str, str], dict[str, Any]]:
    """The verdict cache: `{(case_id, pair_key): combined verdict}` from `judgments/` (FR-A-064).

    A judge with one order folder counts the other as `unjudged`; a judge a pair lacks
    entirely counts `unjudged` in both orders; more than two order folders are refused.
    The combined dict is `judge.combine_judges` output plus `detail` (each order's verdict,
    `decisive_factor` and `reason`, for the private file)."""
    found: dict[tuple[str, str], dict[str, dict[str, dict[str, Any]]]] = {}
    judges: set[str] = set()
    for path in sorted((study / "judgments").glob("*/*/*/verdict.json")):
        case_id, key, folder = path.parts[-4], path.parts[-3], path.parts[-2]
        who, _, order = folder.rpartition("-")
        if not who or not order:
            _die("E-JUDGMENTS", f"judgment folder {folder} is not <judge>-<order>")
        obj = _read_json(path, "E-JUDGMENTS")
        verdict = obj.get("verdict") if isinstance(obj, dict) else None
        found.setdefault((case_id, key), {}).setdefault(who, {})[order] = {
            "order": order,
            "verdict": verdict
            if isinstance(verdict, str) and verdict
            else judge.UNJUDGED,
            "decisive_factor": obj.get("decisive_factor")
            if isinstance(obj, dict)
            else None,
            "reason": obj.get("reason") if isinstance(obj, dict) else None,
        }
        judges.add(who)
    cache: dict[tuple[str, str], dict[str, Any]] = {}
    for pair, by_judge in found.items():
        per_judge: dict[str, dict[str, Any]] = {}
        detail: dict[str, list[dict[str, Any]]] = {}
        for who in sorted(judges):
            orders = [by_judge.get(who, {})[o] for o in sorted(by_judge.get(who, {}))]
            if len(orders) > 2:
                _die(
                    "E-JUDGMENTS",
                    f"{pair[0]}/{pair[1]}: judge {who} has more than two orders",
                )
            verdicts = [o["verdict"] for o in orders] + [judge.UNJUDGED] * (
                2 - len(orders)
            )
            per_judge[who] = judge.combine_orders(verdicts[0], verdicts[1])
            detail[who] = orders
        combined = judge.combine_judges(per_judge)
        combined["detail"] = detail
        cache[pair] = combined
    return cache


# ---------------------------------------------------------------- one call (cell)


def _cell_rows(base: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for path in [
        base / "out" / "models.jsonl",
        *sorted(base.glob("seats/*/out/models.jsonl")),
    ]:
        if path.is_file():
            try:
                rows.extend(calls.read_calls(path))
            except calls.CallsError as exc:
                _die(exc.code, str(exc))
    return rows


def _cell_result(base: Path) -> dict[str, Any] | None:
    path = base / "out" / "result.json"
    if not path.is_file():
        return None
    obj = _read_json(path, "E-RESULT")
    rows = obj.get("decisions") if isinstance(obj, dict) else None
    if not (isinstance(rows, list) and rows and isinstance(rows[0], dict)):
        return None
    return rows[0]


def _sum(values: list[Any]) -> float | int | None:
    return None if not values or any(v is None for v in values) else sum(values)


def read_cell(
    study: Path,
    arm: str,
    case: str,
    repeat: int,
    units: Mapping[str, Mapping[str, Any]] | None,
) -> dict[str, Any]:
    """One (arm, case, repeat) call: whether it is VALID, its result row and its cost.

    VALID needs: run-state entries whose latest attempt of every unit is `complete-valid`; an
    evidence row for each of those calls with proof `gateway` and status `served` (NFR-A-002:
    no score from a call without gateway proof); and a result row. A failed row is VALID.
    """
    base = study / "runs" / arm / case / f"run-{repeat}"
    rows = _cell_rows(base)
    cell: dict[str, Any] = {
        "valid": False,
        "reason": None,
        "failed": False,
        "pick": None,
        "rationale": None,
        "tokens": None,
        "seconds": None,
        "timeouts": sum(1 for r in rows if r["outcome"] == "timeout"),
    }
    if not units:
        cell["reason"] = "no call recorded"
        return cell
    for unit, entry in sorted(units.items()):
        if entry["state"] != "complete-valid":
            cell["reason"] = f"{unit} is {entry['state']}"
            return cell
    by_id = {r["call_id"]: r for r in rows}
    used = []
    for unit, entry in sorted(units.items()):
        row = by_id.get(entry["call_id"])
        if row is None:
            cell["reason"] = f"no evidence row for {unit}"
            return cell
        if row["proof"] != "gateway" or row["status"] != "served":
            cell["reason"] = f"no gateway proof for {unit}"
            return cell
        used.append(row)
    result = _cell_result(base)
    if result is None:
        cell["reason"] = "no result row"
        return cell
    cell["valid"] = True
    cell["failed"] = (
        result.get("status") == "failed" or result.get("pick_option_id") is None
    )
    if not cell["failed"]:
        cell["pick"] = {
            "pick_option_id": result.get("pick_option_id"),
            "pick_text": result.get("pick_text") or "",
        }
    cell["rationale"] = result.get("rationale")
    cell["tokens"] = _sum(
        [
            None
            if r["tokens_in"] is None or r["tokens_out"] is None
            else r["tokens_in"] + r["tokens_out"]
            for r in used
        ]
    )
    cell["seconds"] = _sum([r["seconds"] for r in used])
    helpers = base / "out" / "helpers.json"  # the calls of no seat of a decide arm
    if helpers.is_file():
        cost = _read_json(helpers, "E-RESULT")
        for name in ("tokens", "seconds"):
            cell[name] = _sum([cell[name], cost.get(name)])
    return cell


# ---------------------------------------------------------------- verdict lookups


def _relative(combined: Mapping[str, Any] | None, first_id: str, second_id: str) -> str:
    """`a` when the verdict favours the first side, `b` the second, `equal`, or `unknown`."""
    if combined is None:
        return "unknown"
    verdict = combined["verdict"]
    if verdict == first_id:
        return "a"
    if verdict == second_id:
        return "b"
    return "equal" if verdict == judge.EQUAL else "unknown"


def _pair(
    public: Mapping[str, Any],
    pick_a: Mapping[str, Any],
    pick_b: Mapping[str, Any],
    verdicts: Mapping[tuple[str, str], Mapping[str, Any]],
) -> tuple[str, str | None, Mapping[str, Any] | None]:
    """(relative verdict, pair key, combined verdict) of two picks; `same` when both are the
    same decision and `unknown` (key None) when a pick cannot be placed in a pair."""
    try:
        a, b = judge.resolve_sides(public, pick_a, pick_b)
    except ValueError:
        return "unknown", None, None
    if a["id"] == b["id"]:
        return "same", None, None
    key = judge.pair_key(a["id"], b["id"])
    combined = verdicts.get((public["case_id"], key))
    return _relative(combined, a["id"], b["id"]), key, combined


def call_outcome(
    public: Mapping[str, Any],
    human_option_id: str,
    cell: Mapping[str, Any],
    verdicts: Mapping[tuple[str, str], Mapping[str, Any]],
) -> dict[str, Any]:
    """FR-A-070: `failed` for a failed row; `agree` for the owner's option; otherwise the
    cached verdict of (arm option, owner option) as better, worse, equal or unknown.
    `unjudged` and `insufficient_evidence` are unknown, never equal."""
    if cell["failed"]:
        return {"outcome": "failed", "pair_key": None, "verdict": None}
    owner = {"pick_option_id": human_option_id, "pick_text": ""}
    if cell["pick"]["pick_option_id"] == human_option_id:
        return {"outcome": "agree", "pair_key": None, "verdict": None}
    rel, key, combined = _pair(public, cell["pick"], owner, verdicts)
    outcome = {"a": "better", "b": "worse", "equal": "equal"}.get(rel, "unknown")
    return {
        "outcome": outcome,
        "pair_key": key,
        "verdict": None if combined is None else combined["verdict"],
    }


# ---------------------------------------------------------------- per-arm scores


def _rate(k: int, n: int) -> dict[str, Any]:
    lo, hi = _interval(stats.wilson(k, n))
    return {"k": k, "n": n, "value": _r(k / n) if n else None, "lo": lo, "hi": hi}


def _score_arm(
    arm: str,
    ctx: Mapping[str, Any],
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    plan, cells, publics, keys = ctx["plan"], ctx["cells"], ctx["publics"], ctx["keys"]
    repeats = ctx["repeats"]
    case_ids = ctx["case_ids"]
    valid_cases: list[str] = []
    rows: list[dict[str, Any]] = []
    for cid in case_ids:
        valid_cells = [
            cells[(arm, cid, i)]
            for i in range(1, repeats + 1)
            if cells[(arm, cid, i)]["valid"]
        ]
        is_valid_case = len(valid_cells) >= plan["min_valid_repeats"]
        if is_valid_case:
            valid_cases.append(cid)
        for i in range(1, repeats + 1):
            cell = cells[(arm, cid, i)]
            row = {
                "arm_id": arm,
                "case_id": cid,
                "repeat": i,
                "valid": cell["valid"],
                "case_valid": is_valid_case,
                "invalid_reason": cell["reason"],
                "failed": cell["failed"],
                "pick_option_id": None
                if cell["pick"] is None
                else cell["pick"]["pick_option_id"],
                "rationale": cell["rationale"],
                "tokens": cell["tokens"],
                "seconds": cell["seconds"],
                "outcome": None,
                "pair_key": None,
                "verdict": None,
            }
            if cell["valid"] and is_valid_case:
                row.update(
                    call_outcome(
                        publics[cid],
                        keys[cid]["human_option_id"],
                        cell,
                        ctx["verdicts"],
                    )
                )
            rows.append(row)
    scored = [r for r in rows if r["outcome"] is not None]

    # Q (FR-A-071): per case, successes over its calls with a known outcome.
    values: list[float] = []
    lows: list[float] = []
    highs: list[float] = []
    for cid in valid_cases:
        outs = [r["outcome"] for r in scored if r["case_id"] == cid]
        succ = sum(o in _SUCCESS for o in outs)
        known = sum(o in _SUCCESS + _FAILURE for o in outs)
        unk = len(outs) - known
        if known:
            values.append(succ / known)
        lows.append(succ / len(outs))
        highs.append((succ + unk) / len(outs))
    boot = stats.bootstrap(
        values, _mean_fn, plan["bootstrap_seed"], plan["bootstrap_n"]
    )
    boot_lo, boot_hi = _interval(boot)
    per_repeat_q = []
    for i in range(1, repeats + 1):
        outs = [r["outcome"] for r in scored if r["repeat"] == i]
        per_repeat_q.append(
            {
                "repeat": i,
                **_rate(
                    sum(o in _SUCCESS for o in outs),
                    sum(o in _SUCCESS + _FAILURE for o in outs),
                ),
            }
        )
    q = {
        "value": _r(_mean(values)),
        "boot_lo": boot_lo,
        "boot_hi": boot_hi,
        "unknown_lo": _r(_mean(lows)),
        "unknown_hi": _r(_mean(highs)),
        "per_repeat": per_repeat_q,
    }

    # Agreement (FR-A-072) and agreement with the removed recommendation.
    per_repeat_agree = []
    for i in range(1, repeats + 1):
        outs = [r["outcome"] for r in scored if r["repeat"] == i]
        per_repeat_agree.append({"repeat": i, **_rate(outs.count("agree"), len(outs))})
    rec_cases = {c for c in valid_cases if keys[c]["had_recommendation"]}
    rec_calls = [r for r in scored if r["case_id"] in rec_cases]
    rec_hits = sum(
        r["pick_option_id"] == keys[r["case_id"]]["agent_recommended_option_id"]
        for r in rec_calls
    )
    agreement = {
        "per_repeat": per_repeat_agree,
        "mean": _r(
            _mean([a["value"] for a in per_repeat_agree if a["value"] is not None])
        ),
        "with_recommendation": _rate(rec_hits, len(rec_calls)),
    }

    # Better, worse, equal, unknown over differing calls (FR-A-073).
    def counts(subset: list[dict[str, Any]]) -> dict[str, Any]:
        b, w, e, u = (
            sum(r["outcome"] == k for r in subset)
            for k in ("better", "worse", "equal", "unknown")
        )
        differing = b + w + e + u
        out: dict[str, Any] = {
            "b": b,
            "w": w,
            "e": e,
            "u": u,
            "differing": differing,
            "rates": None,
        }
        if differing >= plan["per_repeat_min_differing"]:
            out["rates"] = {
                name: _rate(count, differing)
                for name, count in (("b", b), ("w", w), ("e", e), ("u", u))
            }
        return out

    pooled = counts(scored)
    bwe = {
        **{k: pooled[k] for k in ("b", "w", "e", "u", "differing")},
        "per_repeat": [
            {"repeat": i, **counts([r for r in scored if r["repeat"] == i])}
            for i in range(1, repeats + 1)
        ],
    }

    # Stability (FR-A-056; N1): valid cases only, valid repeats only.
    agree_cases = 0
    for cid in valid_cases:
        picks = [r for r in rows if r["case_id"] == cid and r["valid"]]
        tokens = {r["pick_option_id"] for r in picks}
        agree_cases += not any(r["failed"] for r in picks) and len(tokens) == 1
    rates = [a["value"] for a in per_repeat_agree if a["value"] is not None]
    spread = _r(max(rates) - min(rates)) if len(rates) >= 2 else None
    stability = {
        "all_agree_share": _r(agree_cases / len(valid_cases)) if valid_cases else None,
        "all_agree_cases": agree_cases,
        "repeat_range": spread,
        "repeat_min": _r(min(rates)) if rates else None,
        "repeat_max": _r(max(rates)) if rates else None,
        "range_exceeds_flag": spread is not None
        and spread > plan["stability_range_flag"],
    }

    # Invalid, cost.
    entries = [e for e in ctx["state"]["calls"] if e["arm_id"] == arm]
    invalid_calls = sum(e["state"] == "complete-invalid" for e in entries)
    timeouts = sum(
        cells[(arm, c, i)]["timeouts"] for c in case_ids for i in range(1, repeats + 1)
    )
    case_tokens: list[float] = []
    case_seconds: list[float] = []
    for cid in valid_cases:
        valid = [
            cells[(arm, cid, i)]
            for i in range(1, repeats + 1)
            if cells[(arm, cid, i)]["valid"]
        ]
        for bucket, field in ((case_tokens, "tokens"), (case_seconds, "seconds")):
            known = [c[field] for c in valid if c[field] is not None]
            if known:
                bucket.append(math.fsum(known) / len(known))

    arm_scores = {
        "arm_id": arm,
        "valid_cases": len(valid_cases),
        "q": q,
        "agreement": agreement,
        "bwe": bwe,
        "failed": sum(r["outcome"] == "failed" for r in scored),
        "invalid": {
            "cases": len(case_ids) - len(valid_cases),
            "calls": invalid_calls,
            "substitution_rate": _r(invalid_calls / len(entries)) if entries else None,
            "timeouts": timeouts,
        },
        "stability": stability,
        "tokens_per_case": _r(_mean(case_tokens)),
        "seconds_per_case": _r(_mean(case_seconds)),
    }
    return arm_scores, rows


# ---------------------------------------------------------------- comparisons (FR-A-074 to FR-A-077)


def ladder(k_plus: int, k_minus: int) -> str:
    """The four plain outcomes of FR-A-075 from the exact two-sided sign test."""
    if stats.sign_test(k_plus, k_minus) < stats.ALPHA:
        return "BETTER" if k_plus > k_minus else "WORSE"
    return "NOT SHOWN WORSE" if k_plus >= k_minus else "LEANS WORSE"


def _informative(
    outcome: str,
    k_plus: int,
    k_minus: int,
    equal_share: float | None,
    plan: Mapping[str, Any],
) -> str:
    """FR-A-077: NOT SHOWN WORSE and LEANS WORSE print as UNINFORMATIVE when no split of
    k+ + k- can reach p < 0.05, or the combined equal share exceeds the frozen threshold."""
    soft = outcome in ("NOT SHOWN WORSE", "LEANS WORSE")
    flat = stats.min_split(k_plus + k_minus) is None
    over = equal_share is not None and _frac(equal_share) > _frac(
        plan["equal_share_max"]
    )
    return "UNINFORMATIVE" if soft and (flat or over) else outcome


def _direct_pair(
    public: Mapping[str, Any],
    y: Mapping[str, Any],
    x: Mapping[str, Any],
    verdicts: Mapping[tuple[str, str], Mapping[str, Any]],
) -> dict[str, Any]:
    """FR-A-074: the score of one pair of repeats (None when unresolved) and its kind."""
    if y["failed"] and x["failed"]:
        return {"kind": "both-failed", "score": 0, "key": None, "verdict": None}
    if x["failed"]:
        return {"kind": "x-failed", "score": 1, "key": None, "verdict": None}
    if y["failed"]:
        return {"kind": "y-failed", "score": -1, "key": None, "verdict": None}
    rel, key, combined = _pair(public, y["pick"], x["pick"], verdicts)
    verdict = None if combined is None else combined["verdict"]
    table = {
        "same": ("same-pick", 0),
        "a": ("y-better", 1),
        "b": ("x-better", -1),
        "equal": ("judged-equal", 0),
    }
    kind, score = table.get(rel, ("unresolved", None))
    return {"kind": kind, "score": score, "key": key, "verdict": verdict}


def _compare(
    y: str, x: str, role: str, reading: str | None, ctx: Mapping[str, Any]
) -> tuple[dict[str, Any], dict[str, Any]]:
    plan, cells, repeats = ctx["plan"], ctx["cells"], ctx["repeats"]
    n = len(ctx["case_ids"])
    counts = {
        k: 0
        for k in (
            "same-pick",
            "judged-equal",
            "both-failed",
            "unresolved",
            "x-failed",
            "y-failed",
            "y-better",
            "x-better",
        )
    }
    required: dict[tuple[str, str], str] = {}
    case_scores: list[float] = []
    non_comparable: list[dict[str, Any]] = []
    detail: list[dict[str, Any]] = []
    for cid in ctx["case_ids"]:
        pairs = []
        for i in range(1, repeats + 1):
            cy, cx = cells[(y, cid, i)], cells[(x, cid, i)]
            if not (cy["valid"] and cx["valid"]):
                continue
            res = _direct_pair(ctx["publics"][cid], cy, cx, ctx["verdicts"])
            res["repeat"] = i
            counts[res["kind"]] += 1
            if res["kind"] in ("y-better", "x-better", "judged-equal", "unresolved"):
                required[(cid, res["key"] or f"?{i}")] = (
                    "equal"
                    if res["kind"] == "judged-equal"
                    else ("unresolved" if res["kind"] == "unresolved" else "decided")
                )
            pairs.append(res)
        resolved = [p["score"] for p in pairs if p["score"] is not None]
        comparable = len(resolved) >= plan["min_comparable_pairs"]
        score = math.fsum(resolved) / len(resolved) if resolved else None
        if comparable:
            case_scores.append(score)
        else:
            non_comparable.append(
                {
                    "case_id": cid,
                    "reason": (
                        f"{len(resolved)} resolved pair(s) among {len(pairs)} repeat(s) valid in both arms; "
                        f"{plan['min_comparable_pairs']} needed"
                    ),
                }
            )
        detail.append(
            {
                "case_id": cid,
                "comparable": comparable,
                "score": _r(score),
                "pairs": pairs,
            }
        )
    k_plus = sum(s > 0 for s in case_scores)
    k_minus = sum(s < 0 for s in case_scores)
    total = k_plus + k_minus
    unresolved_pairs = sum(v == "unresolved" for v in required.values())
    unresolved_share = unresolved_pairs / len(required) if required else 0.0
    equal_share = (
        sum(v == "equal" for v in required.values()) / len(required)
        if required
        else None
    )
    cp_lo, cp_hi = _interval(stats.clopper_pearson(k_plus, total))
    boot_lo, boot_hi = _interval(
        stats.bootstrap(
            case_scores, _mean_fn, plan["bootstrap_seed"], plan["bootstrap_n"]
        )
    )
    split = stats.min_split(total)

    needed = math.ceil(
        _frac(plan["comparable_fraction"]) * n
    )  # exact: Fraction, not float
    reasons = []
    if len(case_scores) < needed:
        reasons.append(f"{len(case_scores)} comparable cases, fewer than {needed}")
    if len(required) and _frac(unresolved_pairs) > _frac(plan["unresolved_max"]) * len(
        required
    ):
        reasons.append(
            f"{unresolved_pairs} of {len(required)} required pairs unresolved"
        )
    if not ctx["calibration_passed"]:
        reasons.append("judge calibration failed")
    if not ctx["isolation_ok"]:
        reasons.append("isolation failed")
    if y == REFERENCE_ARM:
        outcome = "REFERENCE ONLY"
    elif reasons:
        outcome = "NO VERDICT"
    else:
        outcome = _informative(
            ladder(k_plus, k_minus), k_plus, k_minus, equal_share, plan
        )

    def worst(kp: int, km: int) -> dict[str, Any]:
        return {
            "k_plus": kp,
            "k_minus": km,
            "p_sign": _r(stats.sign_test(kp, km)),
            "outcome": _informative(ladder(kp, km), kp, km, equal_share, plan),
        }

    m = len(non_comparable)
    comp: dict[str, Any] = {
        "y": y,
        "x": x,
        "role": role,
        "reading": reading,
        "k_plus": k_plus,
        "k_minus": k_minus,
        "p_sign": _r(stats.sign_test(k_plus, k_minus)),
        "cp_lo": cp_lo,
        "cp_hi": cp_hi,
        "min_split": None if split is None else list(split),
        "mean_direct": {
            "value": _r(_mean(case_scores)),
            "boot_lo": boot_lo,
            "boot_hi": boot_hi,
        },
        "same_pick_ties": counts["same-pick"],
        "judged_equal_ties": counts["judged-equal"],
        "both_failed_ties": counts["both-failed"],
        "unresolved_pairs": unresolved_pairs,
        "required_pairs": len(required),
        "comparable": len(case_scores),
        "comparable_needed": needed,
        "non_comparable": non_comparable,
        "unresolved_share": _r(unresolved_share),
        "equal_share": _r(equal_share),
        "worst_case": {
            "as_k_minus": worst(k_plus, k_minus + m),
            "as_k_plus": worst(k_plus + m, k_minus),
        },
        "no_verdict_reasons": reasons,
        "outcome": outcome,
        "outcome_text": outcome_text(outcome),
        "coverage_line": COVERAGE_LINE,
    }
    comp["lines"] = comparison_lines(comp)
    return comp, {"y": y, "x": x, "cases": detail}


# ---------------------------------------------------------------- judges block


def _judges_block(
    verdicts: Mapping[tuple[str, str], Mapping[str, Any]],
) -> dict[str, Any]:
    names = sorted({j for v in verdicts.values() for j in v["per_judge"]})
    total = len(verdicts)
    block: dict[str, Any] = {}
    for who in names:
        seen = [v["per_judge"][who] for v in verdicts.values()]
        known = [
            r for r in seen if r["verdict"] not in (judge.INSUFFICIENT, judge.UNJUDGED)
        ]
        block[who] = {
            "flip_rate": _r(sum(r["order_sensitive"] for r in known) / len(known))
            if known
            else None,
            "equal_share": _r(
                sum(r["verdict"] == judge.EQUAL for r in seen) / len(seen)
            )
            if seen
            else None,
        }
    block["split_rate"] = (
        _r(sum(v["judges_split"] for v in verdicts.values()) / total) if total else None
    )
    block["combined_equal_share"] = (
        _r(sum(v["verdict"] == judge.EQUAL for v in verdicts.values()) / total)
        if total
        else None
    )
    return block


# ---------------------------------------------------------------- the entry


def _later_reversed(
    arm: str, rows: Sequence[Mapping[str, Any]], keys: Mapping[str, Mapping[str, Any]]
) -> dict[str, Any]:
    picked = [
        r
        for r in rows
        if r["outcome"] is not None and keys[r["case_id"]]["later_reversed"]
    ]
    out: dict[str, Any] = {
        k: sum(r["outcome"] == k for r in picked) for k in CALL_OUTCOMES
    }
    known = sum(out[k] for k in _SUCCESS + _FAILURE)
    out.update(
        cases=sorted({r["case_id"] for r in picked}),
        calls=len(picked),
        q=_r(sum(out[k] for k in _SUCCESS) / known) if known else None,
    )
    return out


def score_study(
    study_dir: str | os.PathLike[str],
    manifest_freeze_root: str,
    *,
    calibration_passed: bool,
    isolation_ok: bool,
    public_dir: str | os.PathLike[str] | None = None,
    plan: Mapping[str, Any] | None = None,
    arm_ids: Sequence[str] | None = None,
    extra_comparisons: Iterable[tuple[str, str]] = (),
    now: str | None = None,
) -> dict[str, Any]:
    """Score a finished study once and write `scores-private.json` and `scores.json`.

    The caller (the CLI entry) has already run `verify` and passes its manifest `freeze_root`
    and the calibration and isolation results it holds. Returns the public scores dict.
    `extra_comparisons` are `(y, x)` pairs labelled exploratory (FR-A-079).
    """
    study = Path(study_dir)
    pub_dir = Path(public_dir) if public_dir is not None else None
    leak.assert_private_root(study)
    study_cfg = _read_json(study / "study.json", "E-NO-STUDY")
    pilot = bool(study_cfg.get("pilot"))
    assert_not_scored(study, pub_dir)
    the_plan = _resolve_plan(study, plan)
    state = assert_no_open_calls(study, manifest_freeze_root)
    check_freeze_roots(study, manifest_freeze_root)

    publics, keys = load_inputs(study)
    case_ids = sorted(publics)
    repeats = int(study_cfg.get("repeats", 3))
    arms = _arm_ids(study, arm_ids)
    units = calls.effective_units(state)
    cells = {
        (arm, cid, i): read_cell(study, arm, cid, i, units.get((arm, cid, i)))
        for arm in arms
        for cid in case_ids
        for i in range(1, repeats + 1)
    }
    ctx = {
        "plan": the_plan,
        "cells": cells,
        "publics": publics,
        "keys": keys,
        "verdicts": load_verdicts(study),
        "repeats": repeats,
        "case_ids": case_ids,
        "state": state,
        "calibration_passed": bool(calibration_passed),
        "isolation_ok": bool(isolation_ok),
    }

    arm_scores, all_rows = [], []
    for arm in arms:
        scores, rows = _score_arm(arm, ctx)
        arm_scores.append(scores)
        all_rows.extend(rows)

    wanted = [
        (y, x, role, reading)
        for y, x, role, reading in PRE_REGISTERED
        if y in arms and x in arms
    ]
    wanted += [
        (y, x, "exploratory", None)
        for y, x in extra_comparisons
        if y in arms and x in arms
    ]
    comparisons, details = [], []
    for y, x, role, reading in wanted:
        comp, detail = _compare(y, x, role, reading, ctx)
        comparisons.append(comp)
        details.append(detail)

    scored_at = now or datetime.now(timezone.utc).strftime(cases.TIME_FORMAT)
    study_id = study_cfg.get("study_id")
    public = {
        "schema": SCORES_SCHEMA,
        "study_id": study_id,
        "freeze_root": manifest_freeze_root,
        "scored_at": scored_at,
        "pilot": pilot,
        "n": len(case_ids),
        "E": study_cfg.get("E"),
        "gates": {
            "calibration_passed": bool(calibration_passed),
            "isolation_ok": bool(isolation_ok),
        },
        "arms": arm_scores,
        "comparisons": comparisons,
        "judges": _judges_block(ctx["verdicts"]),
    }
    private = {
        "schema": PRIVATE_SCHEMA,
        "study_id": study_id,
        "freeze_root": manifest_freeze_root,
        "scored_at": scored_at,
        "cases": {
            cid: {
                "human_option_id": keys[cid]["human_option_id"],
                "agent_recommended_option_id": keys[cid]["agent_recommended_option_id"],
                "had_recommendation": keys[cid]["had_recommendation"],
                "later_reversed": keys[cid]["later_reversed"],
            }
            for cid in case_ids
        },
        "rows": all_rows,
        "verdicts": [
            {
                "case_id": c,
                "pair_key": k,
                **{
                    f: v[f]
                    for f in ("verdict", "order_sensitive", "judges_split", "detail")
                },
                "per_judge": {j: dict(r) for j, r in v["per_judge"].items()},
            }
            for (c, k), v in sorted(ctx["verdicts"].items())
        ],
        "later_reversed": {
            a: _later_reversed(a, [r for r in all_rows if r["arm_id"] == a], keys)
            for a in arms
        },
        "recommendation": {
            "cases_with_recommendation": sum(
                k["had_recommendation"] for k in keys.values()
            ),
            "owner_followed": sum(
                k["had_recommendation"]
                and k["human_option_id"] == k["agent_recommended_option_id"]
                for k in keys.values()
            ),
            "arms": {
                a["arm_id"]: a["agreement"]["with_recommendation"] for a in arm_scores
            },
        },
        "comparison_detail": details,
    }
    public_path, private_path = _score_files(study, pub_dir, pilot)
    marker = study / SCORING_MARKER
    cases.write_text(marker, str(public_path.resolve()), mode=0o600)
    _write_json(private_path, private)
    _write_json(public_path, public)
    marker.unlink()
    return public
