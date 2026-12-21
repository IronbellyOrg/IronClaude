"""Judge calls and judge calibration (LIVE layer).

Split out of `runner.py` (the entry module). No CORE module imports this file.

Requirements: FR-A-060 to FR-A-068 (judge, blinding, both orders, verdict cache), FR-A-065
(direct arm-versus-baseline pairs), FR-A-066 (calibration), RV-2 (key access).

`build_pair_list` is the ONE function of the runner modules that opens `keys/` (it is a
registered key opener in `cases.KEY_OPENERS`, supervisor only): it needs the owner's option of
each case to know which arm picks differ from it. Nothing it returns holds owner words, only
option ids. Every function that builds a judge or probe prompt works from the public case
(`judge.build_pair_prompts`, `judge.build_judge_prompt`) and never names the key folder.

Layout written (the layout `score.py` reads):

    judgments/<case>/<pair_key>/<judge>-<order>/{input.txt, models.jsonl, verdict.json,
        prompt.sha256, timing.json, attempt-<n>/{stdout.jsonl, raw-reply.txt, proxy.log,
        stderr.log, timing.json, complete.json}}
    calibration/<judge>/<probe>-<order>/   (same shape; `order` is 1 or 2)

`verdict.json` is the completion record: `freeze_root`, `verdict` (option ids, `equal`,
`insufficient_evidence` or `unjudged`), `decisive_factor`, `reason`, `order_ids` (the mapping of
Decision 1 and 2 to options, held by the supervisor only) and the output hashes.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide.eval import calls, cases, judge, leak, probes, score
from superclaude.cli.review.decide.eval.runner_env import InputGuard
from superclaude.cli.review.decide.eval.runner_supervisor import Unit, UnitKey

JUDGE_ARM = "judge-calls"  # run-state `arm_id` of judge calls
CALIBRATION_ARM = "calibration-calls"
CALIBRATION_SCHEMA = "decide-eval-calibration/1"
CALIBRATION_FILE = "calibration.json"
# FR-A-066: the fewest correct probes of each set (after both-order folding); a threshold applies
# only to a set that is present (the 14-item form has no real set).
MIN_CORRECT = {"real": 4, "synthetic": 5, "subtle": 4, "control": 2}
MAX_EQUAL = {"subtle": 1}


# ---------------------------------------------------------------- the pair list (key opener)


def _result_pick(
    private: Path, arm: str, case: str, repeat: int
) -> dict[str, Any] | None:
    path = private / "runs" / arm / case / f"run-{repeat}" / "out" / "result.json"
    try:
        row = json.loads(path.read_text(encoding="utf-8"))["decisions"][0]
    except (OSError, ValueError, KeyError, IndexError, TypeError):
        return None
    if row.get("status") != "ok" or not row.get("pick_option_id"):
        return None
    return {
        "pick_option_id": row["pick_option_id"],
        "pick_text": row.get("pick_text") or "",
    }


def build_pair_list(
    case_root: Path,
    private: Path,
    arm_ids: list[str],
    state: dict[str, Any],
    repeats: int,
) -> list[dict[str, Any]]:
    """Every pair the judges must see, from the results and the keys (KEY OPENER, supervisor only).

    Per arm, case and VALID repeat whose pick is not the owner's: (the pick, the owner's option).
    Direct pairs (FR-A-065): for each pre-registered comparison `(y, x)` of `score.PRE_REGISTERED`
    and each other arm against the baseline `score.BASELINE_ARM`, the two arms' picks of one
    case and repeat when they differ. A failed row has no pick and no pair. Duplicates are
    removed later, by pair key, where the prompts are built.
    """
    keys = leak.load_study_keys(case_root)
    units = calls.effective_units(state)
    picks: dict[tuple[str, str, int], dict[str, Any]] = {}
    for arm in arm_ids:
        for case in sorted(keys):
            for rep in range(1, repeats + 1):
                cell = units.get((arm, case, rep))
                if not cell or any(
                    e["state"] != "complete-valid" for e in cell.values()
                ):
                    continue
                pick = _result_pick(private, arm, case, rep)
                if pick is not None:
                    picks[(arm, case, rep)] = pick
    pairs: list[dict[str, Any]] = []
    for (_, case, _), pick in sorted(picks.items()):
        owner = {"pick_option_id": keys[case]["human_option_id"], "pick_text": ""}
        if pick["pick_option_id"] != owner["pick_option_id"]:
            pairs.append({"case_id": case, "pick_a": pick, "pick_b": owner})
    compared = {
        (y, x) for y, x, *_ in score.PRE_REGISTERED if y in arm_ids and x in arm_ids
    }
    if score.BASELINE_ARM in arm_ids:
        compared |= {
            (a, score.BASELINE_ARM) for a in arm_ids if a != score.BASELINE_ARM
        }
    for y, x in sorted(compared):
        for case in sorted(keys):
            for rep in range(1, repeats + 1):
                a, b = picks.get((y, case, rep)), picks.get((x, case, rep))
                if a and b and a["pick_option_id"] != b["pick_option_id"]:
                    pairs.append({"case_id": case, "pick_a": a, "pick_b": b})
    return pairs


# ---------------------------------------------------------------- judge units


def _judge_finish(
    order_ids: tuple[str, str], excerpt_ids: list[str], meta: dict[str, Any]
) -> Any:
    def finish(
        _sup: Any, _unit: Unit, reply: str | None, valid: bool
    ) -> dict[str, Any]:
        if not valid:
            out: dict[str, Any] = {
                "verdict": judge.UNJUDGED,
                "cause": "the call was INVALID after its retries",
            }
        else:
            parsed = judge.parse_reply(reply or "", excerpt_ids)
            out = {
                "verdict": judge.verdict_of(parsed, order_ids),
                "decisive_factor": parsed.get("decisive_factor"),
                "reason": parsed.get("reason"),
                "evidence_refs": parsed.get("evidence_refs", []),
                "cause": parsed.get("cause"),
            }
        return {**meta, "order_ids": list(order_ids), **out}

    return finish


def _judge_unit(
    *,
    folder: Path,
    key: UnitKey,
    who: dict[str, Any],
    prompt: str,
    run_id: str,
    order_ids: tuple[str, str],
    excerpt_ids: list[str],
    meta: dict[str, Any],
    config: str,
) -> Unit:
    model = str(who["model"])
    return Unit(
        key=key,
        role="judge",
        config=config,
        arm_kind="judge",
        model=model,
        launch=str(who.get("launch_model") or model),
        effort=str(who["effort"]),
        prompt=prompt,
        run_id=run_id,
        base=folder,
        eval_dir=folder,
        models_path=folder / "models.jsonl",
        completion=folder / "verdict.json",
        inputs={"input.txt": prompt},
        finish=_judge_finish(order_ids, excerpt_ids, meta),
        layout="judge",
    )


def judge_units(
    *,
    private: Path,
    case_root: Path,
    study_id: str,
    freeze_root: str,
    pairs: list[dict[str, Any]],
    judges: list[dict[str, Any]],
    guard: InputGuard,
) -> list[Unit]:
    """Four judge calls per distinct pair: each judge, both orders (FR-A-062)."""
    seen: set[tuple[str, str]] = set()
    units: list[Unit] = []
    for pair in pairs:
        case_id = pair["case_id"]
        public_path = case_root / "cases" / f"{case_id}.public.json"
        try:
            built = judge.build_pair_prompts(
                public_path, pair["pick_a"], pair["pick_b"], seed=freeze_root
            )
        except ValueError:  # the two picks are one decision: nothing to judge
            continue
        key = (built["case_id"], built["pair_key"])
        if key in seen:
            continue
        seen.add(key)
        guard.track(public_path)
        excerpt_ids = [e["id"] for e in cases.load_public(public_path)["excerpts"]]
        for who in judges:
            for index, (order, prompt) in enumerate(
                zip(built["orders"], built["prompts"]), start=1
            ):
                tag = f"{who['id']}-{index}"
                units.append(
                    _judge_unit(
                        folder=private
                        / "judgments"
                        / case_id
                        / built["pair_key"]
                        / tag,
                        key=UnitKey(
                            JUDGE_ARM, case_id, 1, f"{built['pair_key']}:{tag}"
                        ),
                        who=who,
                        prompt=prompt,
                        run_id=f"{study_id}-{case_id}-{built['pair_key']}-{tag}",
                        order_ids=(order[0], order[1]),
                        excerpt_ids=excerpt_ids,
                        meta={
                            "pair_key": built["pair_key"],
                            "judge": who["id"],
                            "order": str(index),
                        },
                        config="judge",
                    )
                )
    return units


# ---------------------------------------------------------------- calibration


def probe_pair(probe: dict[str, Any], seed: str) -> dict[str, Any]:
    """The two options a probe compares and their two presentation orders.

    A probe whose label is an option id compares that option with the first other option;
    `equal` and `insufficient_evidence` probes compare `o1` and `o2` (ambiguity resolved
    literally: the probe file names no pair). The first order is seeded like a case pair."""
    ids = [o["id"] for o in probe["options"]]
    label = probe["label"]
    first = label if label in ids else ids[0]
    second = next(i for i in ids if i != first)
    key = judge.pair_key(first, second)
    low, high = sorted((first, second))
    order = (
        [high, low]
        if judge.first_order_is_swapped(seed, probe["probe_id"], key)
        else [low, high]
    )
    return {"pair_key": key, "orders": [order, order[::-1]]}


def build_probe_prompt(probe: dict[str, Any], first: str, second: str) -> str:
    """One calibration prompt: the judge prompt over the probe's own context (no label)."""
    view = probes.public_view(probe)
    texts = {o["id"]: o["text"] for o in view["options"]}
    public = {
        "decision": {
            "context": view["context"],
            "question": view["question"],
            "options": view["options"],
        }
    }
    return judge.build_judge_prompt(
        public,
        {"id": first, "text": texts[first]},
        {"id": second, "text": texts[second]},
    )


def load_probes(folder: Path) -> list[dict[str, Any]]:
    """Every `p*.json` of the probes folder, validated; `cases.CaseError` on a bad one."""
    return [probes.load_probe(p) for p in sorted(folder.glob("p*.json"))]


def calibration_units(
    *,
    private: Path,
    study_id: str,
    freeze_root: str,
    probe_list: list[dict[str, Any]],
    judges: list[dict[str, Any]],
) -> list[Unit]:
    units: list[Unit] = []
    for probe in probe_list:
        pair = probe_pair(probe, freeze_root)
        for who in judges:
            for index, order in enumerate(pair["orders"], start=1):
                tag = f"{who['id']}-{index}"
                units.append(
                    _judge_unit(
                        folder=private
                        / "calibration"
                        / who["id"]
                        / f"{probe['probe_id']}-{index}",
                        key=UnitKey(CALIBRATION_ARM, probe["probe_id"], 1, tag),
                        who=who,
                        prompt=build_probe_prompt(probe, order[0], order[1]),
                        run_id=f"{study_id}-calibration-{probe['probe_id']}-{tag}",
                        order_ids=(order[0], order[1]),
                        excerpt_ids=[],
                        meta={
                            "probe_id": probe["probe_id"],
                            "judge": who["id"],
                            "order": str(index),
                        },
                        config="calibration",
                    )
                )
    return units


def _folded(private: Path, who: str, probe_id: str) -> tuple[list[str], str]:
    verdicts = []
    for index in (1, 2):
        path = private / "calibration" / who / f"{probe_id}-{index}" / "verdict.json"
        try:
            verdicts.append(
                str(json.loads(path.read_text(encoding="utf-8")).get("verdict"))
            )
        except (OSError, ValueError, AttributeError):
            verdicts.append(judge.UNJUDGED)
    return verdicts, judge.combine_orders(verdicts[0], verdicts[1])["verdict"]


def _set_counts(probe_list: list[dict[str, Any]]) -> dict[str, int]:
    return {s: sum(p["set"] == s for p in probe_list) for s in probes.SETS}


def probe_counts_ok(probe_list: list[dict[str, Any]]) -> bool:
    """True when the set counts are the 19-item form or the 14-item form with no real set."""
    counts = _set_counts(probe_list)
    return counts in (probes.SET_COUNTS, probes.SET_COUNTS_NO_REAL)


def sets_present(probe_list: list[dict[str, Any]]) -> list[str]:
    """The probe sets that hold at least one probe, in `probes.SETS` order."""
    return [s for s, n in _set_counts(probe_list).items() if n]


def evaluate_calibration(
    private: Path,
    probe_list: list[dict[str, Any]],
    judges: list[dict[str, Any]],
    study_id: str,
    freeze_root: str,
) -> dict[str, Any]:
    """The FR-A-066 verdict: each judge, both orders folded, must pass every set present.

    Pass rules, each applied only to a set that is present: real at least 4 of 5 correct;
    synthetic at least 5 of 6 and every `insufficient_evidence` probe correct; subtle at least 4
    of 6 correct and at most 1 `equal`; control both `equal`. A probe folder whose set counts are
    neither the 19-item nor the 14-item (no real set) form fails the study."""
    present = sets_present(probe_list)
    by_set: dict[str, list[dict[str, Any]]] = {s: [] for s in present}
    for probe in probe_list:
        by_set[probe["set"]].append(probe)
    counts_ok = probe_counts_ok(probe_list)
    report: dict[str, Any] = {}
    for who in judges:
        sets: dict[str, Any] = {}
        detail: dict[str, Any] = {}
        for name, members in by_set.items():
            correct = equal = missing = 0
            for probe in members:
                orders, folded = _folded(private, who["id"], probe["probe_id"])
                ok = folded == probe["label"]
                correct += ok
                equal += folded == judge.EQUAL
                if probe["label"] == probes.INSUFFICIENT and not ok:
                    missing += 1
                detail[probe["probe_id"]] = {
                    "set": name,
                    "orders": orders,
                    "folded": folded,
                    "correct": ok,
                }
            passed = (
                counts_ok
                and correct >= MIN_CORRECT[name]
                and equal <= MAX_EQUAL.get(name, len(members))
                and not missing
            )
            sets[name] = {
                "correct": correct,
                "of": len(members),
                "equal": equal,
                "passed": bool(passed),
            }
        report[who["id"]] = {
            "passed": all(s["passed"] for s in sets.values()),
            "sets": sets,
            "probes": detail,
        }
    return {
        "schema": CALIBRATION_SCHEMA,
        "study_id": study_id,
        "freeze_root": freeze_root,
        "passed": bool(report)
        and counts_ok
        and all(r["passed"] for r in report.values()),
        "probe_counts_ok": counts_ok,
        "sets_present": present,
        "judges": report,
    }
