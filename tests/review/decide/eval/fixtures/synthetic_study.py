"""Builder of a synthetic study folder for the score tests (Task 9).

Everything here is invented: case ids, option texts, owner words, picks, rationales and
verdict reasons. No owner text, no real model output. Not a test module (pytest does not
collect it); tests add this folder to `sys.path` and import it.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide.eval import calls, cases

FREEZE_ROOT = "freeze-root-synthetic-0001"
OPTIONS = ["Use the small queue.", "Use the large queue.", "Drop the queue."]
PLAN = {"bootstrap_seed": 917, "bootstrap_n": 200}
T0 = "2026-01-01T00:00:00Z"


def write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj), encoding="utf-8")


def case_id(n: int) -> str:
    return f"c{n:02d}"


def write_case(
    root: Path,
    cid: str,
    *,
    human: str = "o3",
    recommended: str | None = None,
    later_reversed: bool = False,
    n_options: int = 3,
) -> None:
    """One public case file with its excerpt text, plus its key file."""
    text = f"Synthetic fact for {cid}: the queue holds 100 items."
    path = root / "excerpts" / cid / "x01.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    excerpt = {
        "id": "x01",
        "kind": "file",
        "origin_ref": "notes.txt@abc1234",
        "source_at": T0,
        "text_file": str(path),
        "sha256": hashlib.sha256(text.encode()).hexdigest(),
    }
    options = [
        {"id": f"o{i}", "text": f"{OPTIONS[(i - 1) % 3]} (variant {i})"}
        for i in range(1, n_options + 1)
    ]
    public = {
        "schema": cases.CASE_SCHEMA,
        "case_id": cid,
        "cutoff_at": "2026-02-01T00:00:00Z",
        "strata": {
            "option_count": n_options,
            "binary": n_options == 2,
            "override": False,
            "domain": "tooling",
            "week": "2026-W05",
        },
        "decision": {
            "id": "d1",
            "title": "Queue size",
            "question": "How large should the queue be?",
            "options": options,
            "source_refs": [],
            "context": cases.render_context([{**excerpt, "text": text}]),
        },
        "excerpts": [excerpt],
        "recommendation_stripped": True,
    }
    write_json(root / "cases" / f"{cid}.public.json", public)
    key = {
        "schema": cases.KEY_SCHEMA,
        "case_id": cid,
        "human_option_id": human,
        "owner_words": "Synthetic invented owner words for the tests only.",
        "owner_words_ref": {"kind": "comment", "ref": "synthetic-1", "at": T0},
        "agent_recommended_option_id": recommended,
        "had_recommendation": recommended is not None,
        "later_reversed": later_reversed,
        "later_answer_ref": None,
    }
    write_json(root / "keys" / f"{cid}.key.json", key)


def write_cell(
    root: Path,
    arm: str,
    cid: str,
    rep: int,
    *,
    pick: str | None = "o1",
    failed: bool = False,
    state: str = "complete-valid",
    proof: str = "gateway",
    status: str = "served",
    freeze_root: str = FREEZE_ROOT,
    tokens: tuple[int | None, int | None] = (100, 20),
    seconds: float | None = 2.0,
    outcome: str = "ok",
    units: tuple[str, ...] = ("v0",),
) -> list[dict[str, Any]]:
    """One (arm, case, repeat) folder; returns its run-state entries."""
    base = root / "runs" / arm / cid / f"run-{rep}"
    row = {
        "id": "d1",
        "status": "failed" if failed else "ok",
        "pick_option_id": None if failed else pick,
        "pick_text": "" if failed else f"text of {pick}",
        "rationale": "null pick"
        if failed
        else f"Synthetic rationale {arm} {cid} r{rep}.",
    }
    write_json(
        base / "out" / "result.json", {"schema": "decide-result/1", "decisions": [row]}
    )
    entries = []
    lines = []
    for unit in units:
        call_id = f"{arm}-{cid}-r{rep}-{unit}-a1"
        entries.append(
            {
                "call_id": call_id,
                "arm_id": arm,
                "case_id": cid,
                "repeat": rep,
                "unit": unit,
                "attempt": 1,
                "state": state,
                "updated_at": T0,
            }
        )
        lines.append(
            json.dumps(
                {
                    "run_id": f"run-{arm}-{cid}-r{rep}",
                    "config": "v0",
                    "role": "v0",
                    "call_id": call_id,
                    "requested_model": "model-a",
                    "launched_model": "model-a",
                    "served_model": "model-a",
                    "proof": proof,
                    "status": status,
                    "effort": "high",
                    "proxy_slot": 1,
                    "seconds": seconds,
                    "tokens_in": tokens[0],
                    "tokens_out": tokens[1],
                    "outcome": outcome,
                    "evidence_ref": str(base / "eval"),
                }
            )
        )
    (base / "out" / "models.jsonl").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )
    write_json(
        base / "eval" / "complete.json", {"freeze_root": freeze_root, "complete": True}
    )
    return entries


def write_verdict(
    root: Path,
    cid: str,
    pair_key: str,
    by_judge: dict[str, tuple[str, str]],
    freeze_root: str = FREEZE_ROOT,
) -> None:
    """Verdict folders of one pair: `{judge: (verdict in order 1, verdict in order 2)}`."""
    for judge_id, verdicts in by_judge.items():
        for order, verdict in zip(("1", "2"), verdicts, strict=True):
            write_json(
                root
                / "judgments"
                / cid
                / pair_key
                / f"{judge_id}-{order}"
                / "verdict.json",
                {
                    "freeze_root": freeze_root,
                    "verdict": verdict,
                    "decisive_factor": f"synthetic factor {judge_id}",
                    "reason": f"Synthetic reason {judge_id} {order}.",
                },
            )


def agree(verdict: str) -> dict[str, tuple[str, str]]:
    """Both judges, both orders, the same verdict."""
    return {"J1": (verdict, verdict), "J2": (verdict, verdict)}


def make_study(
    root: Path,
    *,
    n_cases: int,
    picks: dict[tuple[str, int, int], str | None],
    arms: tuple[str, ...] = ("v0-t1b", "panel-small3"),
    human: str | dict[int, str] = "o3",
    verdicts: dict[tuple[int, str], dict[str, tuple[str, str]]] | None = None,
    cell_options: dict[tuple[str, int, int], dict[str, Any]] | None = None,
    recommended: dict[int, str] | None = None,
    reversed_cases: tuple[int, ...] = (),
    extra_state: list[dict[str, Any]] | None = None,
    repeats: int = 3,
    pilot: bool = False,
    freeze_root: str = FREEZE_ROOT,
    plan_file: bool = False,
) -> Path:
    """Build a whole study folder under `root` and return it.

    `picks[(arm, case number, repeat)]` is the option id an arm picked (default `o1`);
    `cell_options` overrides `write_cell` arguments per cell (failed, state, proof, ...);
    `verdicts[(case number, pair key)]` is a `write_verdict` mapping.
    """
    root.mkdir(parents=True, exist_ok=True)
    write_json(
        root / "study.json",
        {"study_id": "synthetic-s1", "repeats": repeats, "pilot": pilot, "E": n_cases},
    )
    for n in range(1, n_cases + 1):
        write_case(
            root,
            case_id(n),
            human=human[n] if isinstance(human, dict) else human,
            recommended=(recommended or {}).get(n),
            later_reversed=n in reversed_cases,
        )
    state = calls.new_run_state("synthetic-s1", freeze_root)
    for arm in arms:
        for n in range(1, n_cases + 1):
            for rep in range(1, repeats + 1):
                opts = (cell_options or {}).get((arm, n, rep), {})
                pick = picks.get((arm, n, rep), "o1")
                opts = {"freeze_root": freeze_root, **opts}
                for entry in write_cell(root, arm, case_id(n), rep, pick=pick, **opts):
                    calls.record_call(state, entry)
    for entry in extra_state or []:
        calls.record_call(state, entry)
    calls.write_run_state(root / calls.RUN_STATE_FILE, state)
    for (n, key), by_judge in (verdicts or {}).items():
        write_verdict(root, case_id(n), key, by_judge, freeze_root)
    if plan_file:
        (root / "analysis-plan.md").write_text(
            "# Plan\n\n- `bootstrap_seed`: 917\n- bootstrap_n: 200\n- `comparable_fraction`: 0.9\n",
            encoding="utf-8",
        )
    return root
