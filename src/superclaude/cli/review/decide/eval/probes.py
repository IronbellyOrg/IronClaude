"""Calibration probes: the `decide-eval-probe/1` schema and `eval build-probes` (CORE layer).

FR-A-066 and RV-11. The 19 probe items are 5 real-case probes (from decisions beyond the
drawn 30, one option rewritten to break a constraint the context states), 6 synthetic
pairs (two of them `insufficient_evidence`), 6 subtle probes and 2 equal controls (one
option and its paraphrase). A study with no real-case set uses the 14-item form (the same
without the 5 real probes). Every probe carries a `label` and a `label_basis`; a label
never rests on the owner's authority or on hindsight, and a probe with no `label_basis`
is refused. Probes are written under `<private data root>/probes/`.

Real and subtle probes that start from a case read it through `cases.load_public` only.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide.eval import cases
from superclaude.cli.review.decide.eval.cases import CaseError

PROBE_SCHEMA = "decide-eval-probe/1"
SETS = ("real", "synthetic", "subtle", "control")
# FR-A-066: how many items each set holds, 19 in all.
SET_COUNTS = {"real": 5, "synthetic": 6, "subtle": 6, "control": 2}
# The 14-item form for a study with no real-case probe set (owner30 at n = 16).
SET_COUNTS_NO_REAL = {"real": 0, "synthetic": 6, "subtle": 6, "control": 2}
SYNTHETIC_INSUFFICIENT = 2
EQUAL = "equal"
INSUFFICIENT = "insufficient_evidence"
_PROBE_ID_RE = re.compile(r"p[0-9]{2}")
# A label basis may not rest on the owner's authority or on hindsight (FR-A-066).
_FORBIDDEN_BASIS_RES = (
    re.compile(
        r"(?i)\bowner\b[^.\n]{0,60}\b(?:chose|picked|decided|approved|preferred|selected"
        r"|ruled|answered|said|wants?|prefers?)\b"
    ),
    re.compile(r"(?i)\bhuman(?:'s)? (?:chose|pick|picked|answer|choice)\b"),
    re.compile(r"(?i)\bhindsight\b|\blater (?:reversed|turned out|proved|shown)\b"),
    re.compile(r"(?i)\bturned out\b|\bin the end\b|\bwas later\b|\bthe answer was\b"),
)


def _basis_problem(basis: Any) -> str | None:
    if not (isinstance(basis, str) and basis.strip()):
        return "label_basis is missing"
    for rx in _FORBIDDEN_BASIS_RES:
        if rx.search(basis):
            return "label_basis rests on the owner's authority or on hindsight"
    return None


def validate_probe(obj: Any) -> list[str]:
    """Problems with one decide-eval-probe/1 object (empty when valid)."""
    if not isinstance(obj, dict):
        return ["probe is not a JSON object"]
    problems: list[str] = []
    if obj.get("schema") != PROBE_SCHEMA:
        problems.append(f"schema must be {PROBE_SCHEMA!r}")
    if not (
        isinstance(obj.get("probe_id"), str) and _PROBE_ID_RE.fullmatch(obj["probe_id"])
    ):
        problems.append("probe_id must look like p01")
    if obj.get("set") not in SETS:
        problems.append(f"set must be one of {', '.join(SETS)}")
    for key in ("question", "context"):
        if not isinstance(obj.get(key), str):
            problems.append(f"{key} must be a string")
    if not (isinstance(obj.get("question"), str) and obj["question"].strip()):
        problems.append("question must be non-empty")
    options = obj.get("options")
    ids: list[Any] = []
    if not isinstance(options, list) or len(options) < 2:
        problems.append("options must list at least 2 options")
    else:
        ids = [o.get("id") if isinstance(o, dict) else None for o in options]
        if ids != [f"o{i}" for i in range(1, len(options) + 1)]:
            problems.append("option ids must be o1..oN in order")
        if not all(
            isinstance(o, dict) and isinstance(o.get("text"), str) and o["text"].strip()
            for o in options
        ):
            problems.append("every option needs a non-empty text")
    label = obj.get("label")
    if label not in (*ids, EQUAL, INSUFFICIENT):
        problems.append("label must be an option id, equal or insufficient_evidence")
    elif label == EQUAL and obj.get("set") != "control":
        problems.append("label equal is only for control probes")
    elif label == INSUFFICIENT and obj.get("set") != "synthetic":
        problems.append("label insufficient_evidence is only for synthetic probes")
    elif obj.get("set") == "control" and label != EQUAL:
        problems.append("a control probe has the label equal")
    basis = _basis_problem(obj.get("label_basis"))
    if basis:
        problems.append(basis)
    return problems


def load_probe(path: str | os.PathLike[str]) -> dict[str, Any]:
    """Load one probe file with the FR-A-034 duplicate-key rule."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError as exc:
        raise CaseError(f"cannot read probe {path}: {exc}", "E-PROBE") from exc
    probe = cases.loads_strict(text)
    problems = validate_probe(probe)
    if problems:
        raise CaseError(f"{path}: " + "; ".join(problems), "E-PROBE")
    return probe


def public_view(probe: dict[str, Any]) -> dict[str, Any]:
    """What a judge may see of a probe: no set, no label, no label basis."""
    return {k: probe[k] for k in ("probe_id", "question", "options", "context")}


# ---------------------------------------------------------------- builder


def _from_case(item: dict[str, Any]) -> tuple[str, list[str], str]:
    """Question, option texts and context of an item, from a public case or inline."""
    if "source_case" in item:
        source = Path(item["source_case"])
        root = source.parent.parent
        if any((root / marker).exists() for marker in ("selection.json", "study.key")):
            raise CaseError(
                f"probe source {source} lies in a study root (FR-A-037)", "E-PROBE"
            )
        case = cases.load_public(source)
        decision = case["decision"]
        return (
            decision["question"],
            [o["text"] for o in decision["options"]],
            decision["context"],
        )
    options = item.get("options")
    if not (isinstance(item.get("question"), str) and isinstance(options, list)):
        raise CaseError(
            "probe item needs question and options, or source_case", "E-PROBE"
        )
    return item["question"], [str(t) for t in options], str(item.get("context", ""))


def make_probe(item: dict[str, Any], probe_id: str) -> dict[str, Any]:
    """Build one probe from a spec item; raises CaseError on any rule break."""
    kind = item.get("set")
    if kind not in SETS:
        raise CaseError(f"probe item has an unknown set: {kind!r}", "E-PROBE")
    if kind == "control":
        original, twin = item.get("option"), item.get("paraphrase")
        if not (
            isinstance(original, str)
            and isinstance(twin, str)
            and original.strip()
            and twin.strip()
        ):
            raise CaseError("a control needs `option` and `paraphrase`", "E-PROBE")
        if original.strip() == twin.strip():
            raise CaseError(
                "a control paraphrase must differ from the option", "E-PROBE"
            )
        question, texts, context = (
            str(item.get("question", "")),
            [original, twin],
            str(item.get("context", "")),
        )
        label = EQUAL
    else:
        question, texts, context = _from_case(item)
        label = item.get("label")
        if kind == "real":
            rewrite = item.get("rewrite") or {}
            target = rewrite.get("option_id")
            index = (
                int(target[1:]) - 1
                if isinstance(target, str) and target[1:].isdigit()
                else -1
            )
            if not (0 <= index < len(texts) and isinstance(rewrite.get("text"), str)):
                raise CaseError(
                    "a real probe needs rewrite.option_id and rewrite.text", "E-PROBE"
                )
            texts = [rewrite["text"] if i == index else t for i, t in enumerate(texts)]
            if label == target:
                raise CaseError(
                    "the rewritten option cannot be the better one", "E-PROBE"
                )
    probe = {
        "schema": PROBE_SCHEMA,
        "probe_id": probe_id,
        "set": kind,
        "question": question,
        "options": [{"id": f"o{i}", "text": t} for i, t in enumerate(texts, start=1)],
        "context": context,
        "label": label,
        "label_basis": item.get("label_basis"),
    }
    problems = validate_probe(probe)
    if problems:
        raise CaseError(f"{probe_id}: " + "; ".join(problems), "E-PROBE")
    return probe


def build_probe_set(items: list[Any]) -> list[dict[str, Any]]:
    """Build the probes (ids p01.., in set order real, synthetic, subtle, control).

    Two forms are valid: 19 items (`SET_COUNTS`) or 14 items with no real set
    (`SET_COUNTS_NO_REAL`). Any other count or set mix is refused with `E-PROBE`.
    """
    if not all(isinstance(i, dict) for i in items):
        raise CaseError("every probe item must be an object", "E-PROBE")
    counts = {s: sum(1 for i in items if i.get("set") == s) for s in SETS}
    if not any(
        counts == form and len(items) == sum(form.values())
        for form in (SET_COUNTS, SET_COUNTS_NO_REAL)
    ):
        raise CaseError(
            f"probe counts {counts} are not {SET_COUNTS} or {SET_COUNTS_NO_REAL}",
            "E-PROBE",
        )
    ordered = [i for s in SETS for i in items if i["set"] == s]
    probes = [make_probe(item, f"p{n:02d}") for n, item in enumerate(ordered, start=1)]
    short = [
        p for p in probes if p["set"] == "synthetic" and p["label"] == INSUFFICIENT
    ]
    if len(short) != SYNTHETIC_INSUFFICIENT:
        raise CaseError(
            f"synthetic pairs need exactly {SYNTHETIC_INSUFFICIENT} insufficient_evidence examples",
            "E-PROBE",
        )
    return probes


def write_probes(
    probes: list[dict[str, Any]], folder: str | os.PathLike[str]
) -> list[str]:
    """Write `<folder>/<probe_id>.json` for each probe; refuse a folder inside a git checkout."""
    folder = Path(folder)
    cases.assert_outside_git(folder)
    targets = [folder / f"{p['probe_id']}.json" for p in probes]
    clash = [t.name for t in targets if t.exists()]
    if clash:
        raise CaseError(f"probes already exist: {', '.join(clash)}", "E-PROBE")
    for target, probe in zip(targets, probes):
        cases.write_json(target, probe)
    return [str(t) for t in targets]


def build_probes_main(args: list[str]) -> None:
    """`build-probes --spec <file> [--data-root <dir>]`: writes `<data root>/probes/p01.json`...

    The spec is `{"items": [...19 items, or 14 items with no real set...]}`. Exit 0, 1 on a refused probe or folder
    (`E-PROBE`, `E-PRIVATE-ROOT`), 2 on a usage error.
    """
    parser = argparse.ArgumentParser(
        prog="superclaude review decide eval build-probes", allow_abbrev=False
    )
    parser.add_argument("--spec", required=True)
    parser.add_argument("--data-root")
    parser.add_argument(
        "--folder", default="probes", help="folder name under the data root"
    )
    ns = parser.parse_args(args)
    if not re.fullmatch(r"[A-Za-z0-9_-]+", ns.folder):
        print("E-SPEC: --folder must be a plain folder name", file=sys.stderr)
        sys.exit(2)
    base = Path(ns.data_root) if ns.data_root else cases.data_root()
    try:
        spec = cases.loads_strict(Path(ns.spec).read_text(encoding="utf-8"))
        if not (isinstance(spec, dict) and isinstance(spec.get("items"), list)):
            print("E-SPEC: spec must be an object with an items list", file=sys.stderr)
            sys.exit(2)
        written = write_probes(build_probe_set(spec["items"]), base / ns.folder)
    except (OSError, UnicodeDecodeError) as exc:
        print(f"E-SPEC: {exc}", file=sys.stderr)
        sys.exit(2)
    except CaseError as exc:
        print(f"{exc.code}: {exc}", file=sys.stderr)
        sys.exit(1)
    print(json.dumps({"probes": len(written), "folder": str(base / ns.folder)}))
    sys.exit(0)
