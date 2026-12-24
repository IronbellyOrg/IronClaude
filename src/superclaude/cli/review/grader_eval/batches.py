"""Batches of the grader evaluation: build, render and check (issue 1438).

A batch is one grading prompt of the stop-rule claim grader. The case file
(`tests/review/grader_eval/cases.json`) lists the items and the batches; this module turns a
batch into the synthetic ledger records that `stoprule.py` expects, renders the prompt with its
own `render_batch`, and checks a reply with its own `evaluate_reply` (canary answers included).
`stoprule.py` is loaded by path, and nothing in it is changed.
"""

from __future__ import annotations

import importlib.util
import json
from collections import Counter
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[5]
EVAL_DIR = REPO / "tests/review/grader_eval"
CASES_PATH = EVAL_DIR / "cases.json"
_SKILL = Path(__file__).resolve().parents[3] / "skills/sc-spec-panel-stoprule-protocol"
STOPRULE_PATH = _SKILL / "scripts/stoprule.py"
RUBRIC_PATH = _SKILL / "refs/rubric.md"
CANARIES_PATH = _SKILL / "refs/canaries.json"
SCHEMA = "grader-eval-cases/1"
MAX_CLAIMS = 6

_stoprule: Any = None


class BatchError(Exception):
    """The case data or a batch breaks a rule of the study."""


def stoprule() -> Any:
    """The `stoprule.py` module, loaded by path once."""
    global _stoprule
    if _stoprule is None:
        spec = importlib.util.spec_from_file_location(
            "grader_eval_stoprule", STOPRULE_PATH
        )
        if spec is None or spec.loader is None:
            raise BatchError(f"cannot load {STOPRULE_PATH}")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        _stoprule = module
    return _stoprule


def load_cases(path: Path | str = CASES_PATH) -> dict[str, Any]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if data.get("schema") != SCHEMA:
        raise BatchError(f"{path}: schema must be {SCHEMA}")
    return data


def check_cases(data: dict[str, Any]) -> None:
    """Refuse a batch list that omits or repeats an item, names an unknown item, holds more than
    six claims in a batch or lacks the canary pair."""
    ids = [i["id"] for i in data["items"]]
    if len(set(ids)) != len(ids):
        raise BatchError("duplicate item id")
    seen: list[str] = []
    for b in data["batches"]:
        slots = list(b["map"].values())
        claims = [s["claim"] for s in slots if "claim" in s]
        if len(claims) > MAX_CLAIMS:
            raise BatchError(f"{b['batch']}: more than {MAX_CLAIMS} claims")
        if sorted(s["answer"] for s in slots if "canary" in s) != [False, True]:
            raise BatchError(f"{b['batch']}: needs one blocking and one minor canary")
        seen += claims
    unknown = sorted(set(seen) - set(ids))
    if unknown:
        raise BatchError(f"batches name unknown items: {', '.join(unknown)}")
    count = Counter(seen)
    omitted = sorted(i for i in ids if count[i] == 0)
    repeated = sorted(i for i, n in count.items() if n > 1)
    if omitted or repeated:
        raise BatchError(
            f"the batches omit {omitted or 'no item'} and repeat {repeated or 'no item'}"
        )


def records(data: dict[str, Any]) -> list[dict[str, Any]]:
    """The synthetic ledger records `render_batch` reads: one begin record, a claim and a mark per item."""
    out: list[dict[str, Any]] = [{"k": "begin", "spec_path": None, "ratchet": "off"}]
    for item in data["items"]:
        out.append(
            {
                "k": "claim",
                "id": item["id"],
                "quote": item["quote"],
                "span": item["span"],
                "outcome": item["outcome"],
                "evidence": item["evidence"],
            }
        )
        out.append(
            {
                "k": "mark",
                "id": item["id"],
                "form_ok": True,
                "quote_lines": [],
                "verified": [e.get("kind") == "verified" for e in item["evidence"]],
            }
        )
    return out


def batch(data: dict[str, Any], batch_id: str) -> dict[str, Any]:
    for b in data["batches"]:
        if b["batch"] == batch_id:
            return b
    raise BatchError(f"unknown batch {batch_id}")


def render(data: dict[str, Any], batch_id: str) -> str:
    """The grading prompt of one batch, exactly as `render_batch` of `stoprule.py` builds it."""
    check_cases(data)
    rubric = RUBRIC_PATH.read_text(encoding="utf-8")
    return stoprule().render_batch(
        batch(data, batch_id), records(data), rubric, str(CANARIES_PATH)
    )


def rendered_prompts(data: dict[str, Any]) -> dict[str, str]:
    return {b["batch"]: render(data, b["batch"]) for b in data["batches"]}


def claim_ids(b: dict[str, Any]) -> list[str]:
    return [s["claim"] for s in b["map"].values() if "claim" in s]


def check_reply(
    b: dict[str, Any], reply: str
) -> tuple[dict[str, Any] | None, str | None]:
    """`(grades by slot id, error)` from `evaluate_reply` of `stoprule.py`; a wrong canary answer is an error."""
    return stoprule().evaluate_reply(b, reply)


def claim_verdicts(b: dict[str, Any], grades: dict[str, Any]) -> dict[str, bool]:
    """Item id to its blocking verdict (True means blocking) from checked grades."""
    return {
        s["claim"]: bool(grades[cid]["blocking"])
        for cid, s in b["map"].items()
        if "claim" in s
    }
