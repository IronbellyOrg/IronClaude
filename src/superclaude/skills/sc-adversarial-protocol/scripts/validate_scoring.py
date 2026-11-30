"""Validate adversarial scoring records against the adjacent canonical rubric.

Standard library only. This checks record completeness and arithmetic, not whether
an evaluator's evidence is factually correct. Exit 1 means selection must stop.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

WARNING = "Edge case floor suspended: no variant meets minimum coverage"


def load_rubric(path: Path | None = None) -> dict[str, dict[str, str]]:
    """Read stable IDs and dimensions from A.2, never a second hardcoded rubric."""
    path = path or Path(__file__).resolve().parents[1] / "refs/scoring-protocol.md"
    text = (
        path.read_text(encoding="utf-8").split("## A.2 ", 1)[1].split("## A.3 ", 1)[0]
    )
    rubric = {}
    groups = {}
    dimension = None
    for line in text.splitlines():
        heading = re.fullmatch(r"#### (.+) \(5 criteria\)", line)
        if heading:
            dimension = heading[1]
            if dimension in groups:
                raise ValueError(f"duplicate rubric dimension: {dimension}")
            groups[dimension] = 0
        criterion = re.fullmatch(r"[1-5]\. \[([A-Z]+-[1-5])\] (.+)", line)
        if criterion:
            key, description = criterion.groups()
            if dimension is None or key in rubric:
                raise ValueError(f"unassigned or duplicate rubric ID: {key}")
            rubric[key] = {"dimension": dimension, "criterion": description}
            groups[dimension] += 1
    if len(rubric) != 30 or len(groups) != 6 or set(groups.values()) != {5}:
        raise ValueError(
            "rubric must contain 30 unique IDs across six dimensions of five"
        )
    if sum(key.startswith("INV-") for key in rubric) != 5:
        raise ValueError("rubric must contain five invariant IDs")
    return rubric


def _text(value: object, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label}: nonempty text required")
    return value


def _score(value: object, label: str) -> float:
    if (
        type(value) not in (int, float)
        or not 0 <= value <= 1
        or not math.isfinite(value)
    ):
        raise ValueError(f"{label}: finite score in [0,1] required")
    return float(value)


def _equal(value: object, expected: int, label: str) -> None:
    if type(value) is not int or value != expected:
        raise ValueError(f"{label}: expected integer {expected}, got {value!r}")


def _rows(rows: object, allowed: set[str], label: str, complete: bool) -> dict:
    if not isinstance(rows, list):
        raise ValueError(f"{label}: criterion rows must be a list")
    result = {}
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError(f"{label}: each criterion row must be an object")
        key = row.get("id")
        if not isinstance(key, str) or key not in allowed:
            raise ValueError(f"{label}: unknown criterion ID {key!r}")
        if key in result:
            raise ValueError(f"{label}: duplicate criterion ID {key}")
        if row.get("verdict") not in ("MET", "NOT MET"):
            raise ValueError(f"{label}/{key}: verdict must be MET or NOT MET")
        _text(row.get("claim"), f"{label}/{key}/claim")
        evidence = _text(row.get("evidence"), f"{label}/{key}/evidence")
        if row["verdict"] == "MET" and evidence.strip().casefold().startswith(
            "no evidence found"
        ):
            raise ValueError(f"{label}/{key}: MET cannot use a no-evidence finding")
        result[key] = row
    if complete and result.keys() != allowed:
        raise ValueError(
            f"{label}: missing criterion IDs {sorted(allowed - result.keys())}"
        )
    return result


def validate_record(record: object) -> dict:
    """Reject inconsistent reported values; return reconciled facts for the report."""
    rubric = load_rubric()
    if not isinstance(record, dict) or record.get("schema") != "adversarial-scoring/1":
        raise ValueError("schema must be adversarial-scoring/1")
    variants = record.get("variants")
    if not isinstance(variants, list) or not 2 <= len(variants) <= 10:
        raise ValueError("variants must contain 2-10 candidate objects")
    ids = set(rubric)
    dimensions = dict.fromkeys(item["dimension"] for item in rubric.values())
    computed = []
    seen = set()
    for variant in variants:
        if not isinstance(variant, dict):
            raise ValueError("variant must be an object")
        name = _text(variant.get("id"), "variant/id")
        if name in seen:
            raise ValueError(f"duplicate variant ID: {name}")
        seen.add(name)
        first = _rows(variant.get("pass_1"), ids, f"{name}/pass_1", True)
        second = _rows(variant.get("pass_2"), ids, f"{name}/pass_2", True)
        resolved = _rows(
            variant.get("reconciliation"), ids, f"{name}/reconciliation", False
        )
        disagreements = {
            key for key in ids if first[key]["verdict"] != second[key]["verdict"]
        }
        if resolved.keys() != disagreements:
            raise ValueError(
                f"{name}: reconciliation IDs must equal disagreements {sorted(disagreements)}"
            )
        final = {}
        for key in rubric:
            if key in disagreements:
                row = resolved[key]
                for field, source in (
                    ("pass_1_evidence", first),
                    ("pass_2_evidence", second),
                ):
                    if row.get(field) != source[key]["evidence"]:
                        raise ValueError(
                            f"{name}/{key}: reconciliation must cite exact {field}"
                        )
                final[key] = row
            else:
                final[key] = first[key]
        subtotals = dict.fromkeys(dimensions, 0)
        for key, row in final.items():
            subtotals[rubric[key]["dimension"]] += row["verdict"] == "MET"
        reported = variant.get("subtotals")
        if not isinstance(reported, dict) or reported.keys() != subtotals.keys():
            raise ValueError(f"{name}: subtotals must name all six dimensions")
        for dimension, count in subtotals.items():
            _equal(reported[dimension], count, f"{name}/subtotal/{dimension}")
        total = sum(subtotals.values())
        _equal(variant.get("total_met"), total, f"{name}/total_met")
        _equal(variant.get("denominator"), len(rubric), f"{name}/denominator")
        qual = total / len(rubric)
        quant = _score(variant.get("quant_score"), f"{name}/quant_score")
        combined = (quant + qual) / 2
        for field, expected in (("qual_score", qual), ("variant_score", combined)):
            actual = _score(variant.get(field), f"{name}/{field}")
            if not math.isclose(actual, expected, rel_tol=0, abs_tol=1e-9):
                raise ValueError(f"{name}/{field}: expected {expected}, got {actual}")
        invariant_met = sum(
            final[key]["verdict"] == "MET" for key in ids if key.startswith("INV-")
        )
        computed.append(
            {
                "id": name,
                "subtotals": subtotals,
                "total_met": total,
                "denominator": len(rubric),
                "qual_score": qual,
                "quant_score": quant,
                "variant_score": combined,
                "invariant_met": invariant_met,
                "final": list(final.values()),
            }
        )
    suspended = all(item["invariant_met"] == 0 for item in computed)
    if (
        type(record.get("floor_suspended")) is not bool
        or record["floor_suspended"] != suspended
    ):
        raise ValueError(f"floor_suspended must be {suspended}")
    warning = WARNING if suspended else None
    if "floor_warning" not in record or record["floor_warning"] != warning:
        raise ValueError(f"floor_warning must be {warning!r}")
    for source, result in zip(variants, computed):
        eligible = suspended or result["invariant_met"] >= 1
        if type(source.get("eligible")) is not bool or source["eligible"] != eligible:
            raise ValueError(f"{result['id']}/eligible must be {eligible}")
        result["eligible"] = eligible
    selected = record.get("selected_base")
    if not isinstance(selected, str) or selected not in seen:
        raise ValueError("selected_base must name a candidate")
    if not next(item["eligible"] for item in computed if item["id"] == selected):
        raise ValueError("selected_base is ineligible under the invariant floor")
    return {
        "floor_suspended": suspended,
        "floor_warning": warning,
        "variants": computed,
        "selected_base": selected,
    }


def _unique_keys(pairs: list) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    args = parser.parse_args()
    try:
        record = json.loads(
            args.record.read_text(encoding="utf-8"), object_pairs_hook=_unique_keys
        )
        print(json.dumps(validate_record(record), indent=2, allow_nan=False))
    except (OSError, ValueError, IndexError) as error:
        print(f"Invalid scoring record: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
