"""Issue 376: source contract and deterministic scoring-record regressions.

Fixtures are synthetic verdict vectors, not observations from a model debate.
SCORING_SOURCE_ROOT permits the identical source regression on a preserved baseline.
"""

import copy
import importlib.util
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SOURCE = Path(os.environ.get("SCORING_SOURCE_ROOT", ROOT))
REL = Path("src/superclaude/skills/sc-adversarial-protocol")
GROUPS = {
    "Completeness": "COMP",
    "Correctness": "CORR",
    "Structure": "STR",
    "Clarity": "CLR",
    "Risk Coverage": "RISK",
    "Invariant & Edge Case Coverage": "INV",
}
IDS = {f"{prefix}-{i}" for prefix in GROUPS.values() for i in range(1, 6)}


@pytest.fixture
def validator():
    path = ROOT / REL / "scripts/validate_scoring.py"
    spec = importlib.util.spec_from_file_location("scoring_376", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def make_record(*met_sets):
    """Construct independent, fully explicit test verdicts and claimed summaries."""
    if not met_sets:
        met_sets = (IDS, IDS)
    suspended = not any(key.startswith("INV-") for keys in met_sets for key in keys)
    variants = []
    for index, met in enumerate(met_sets):
        rows = [
            {
                "id": key,
                "claim": f"Synthetic fixture criterion {key}",
                "evidence": f"synthetic-fixture.md#{key}",
                "verdict": "MET" if key in met else "NOT MET",
            }
            for key in sorted(IDS)
        ]
        variants.append(
            {
                "id": chr(65 + index),
                "pass_1": rows,
                "pass_2": copy.deepcopy(rows),
                "reconciliation": [],
                "subtotals": {
                    dimension: len(met & {f"{prefix}-{i}" for i in range(1, 6)})
                    for dimension, prefix in GROUPS.items()
                },
                "total_met": len(met),
                "denominator": 30,
                "qual_score": len(met) / 30,
                "quant_score": 1,
                "variant_score": (1 + len(met) / 30) / 2,
                "eligible": suspended or any(key.startswith("INV-") for key in met),
            }
        )
    return {
        "schema": "adversarial-scoring/1",
        "variants": variants,
        "floor_suspended": suspended,
        "floor_warning": "Edge case floor suspended: no variant meets minimum coverage"
        if suspended
        else None,
        "selected_base": next(v["id"] for v in variants if v["eligible"]),
    }


@pytest.mark.parametrize(
    "name", ["SKILL.md", "refs/debate-protocol.md", "refs/artifact-templates.md"]
)
def test_protocol_contract_no_stale_count(name):
    text = (SOURCE / REL / name).read_text()
    assert "25-criterion" not in text, f"{name}: stale 25-criterion evaluation"
    assert "<N>/25" not in text, f"{name}: stale /25 denominator"


def test_protocol_contract_template_has_floor_and_denominator():
    text = (SOURCE / REL / "refs/artifact-templates.md").read_text()
    section = text.split("## Section 3:", 1)[1].split("## Section 4:", 1)[0]
    for dimension in GROUPS:
        assert f"### {dimension} (5 criteria)" in section
    assert "### Edge Case Floor Check" in section
    assert "<N>/30" in section
    assert "Edge case floor suspended: no variant meets minimum coverage" in section


def test_authoritative_ids_and_complete_template(validator):
    rubric = validator.load_rubric()
    assert set(rubric) == IDS
    assert {row["dimension"] for row in rubric.values()} == set(GROUPS)
    template = (ROOT / REL / "refs/artifact-templates.md").read_text()
    assert re.findall(r"^\| ((?:COMP|CORR|STR|CLR|RISK|INV)-[1-5]) \|", template, re.M)
    rows = re.findall(r"^\| ((?:COMP|CORR|STR|CLR|RISK|INV)-[1-5]) \|", template, re.M)
    assert len(rows) == 30 and set(rows) == IDS
    skill = (ROOT / REL / "SKILL.md").read_text()
    assert "Full 30-criterion" in skill and "Same 30-criterion" in skill
    assert "scoring-record.json" in skill and "validate_scoring.py" in skill
    assert "A nonzero exit or unavailable validator STOPS" in skill


@pytest.mark.parametrize("met,expected", [(IDS, 1.0), (set(), 0.0)])
def test_extreme_scores(validator, met, expected):
    result = validator.validate_record(make_record(met, met))
    assert all(v["qual_score"] == expected for v in result["variants"])
    assert all(0 <= v["variant_score"] <= 1 for v in result["variants"])


def test_zero_invariants_with_eligible_competitor(validator):
    ordinary = {key for key in IDS if not key.startswith("INV-")}
    result = validator.validate_record(make_record(ordinary, {"INV-1"}))
    assert result["variants"][0]["qual_score"] == 25 / 30
    assert result["variants"][0]["eligible"] is False
    assert result["variants"][1]["eligible"] is True
    assert result["selected_base"] == "B"
    assert result["floor_suspended"] is False


def test_all_zero_floor_is_explicitly_suspended(validator):
    ordinary = {key for key in IDS if not key.startswith("INV-")}
    result = validator.validate_record(make_record(ordinary, set()))
    assert result["floor_suspended"] is True
    assert result["floor_warning"] == validator.WARNING
    assert all(v["eligible"] for v in result["variants"])
    assert result["variants"][0]["qual_score"] == 25 / 30


@pytest.mark.parametrize("arm", ["pass_1", "pass_2"])
@pytest.mark.parametrize("kind", ["missing", "duplicate", "unknown"])
def test_reject_incomplete_or_duplicate_pass(validator, arm, kind):
    record = make_record()
    rows = record["variants"][0][arm]
    if kind == "missing":
        rows.pop()
    elif kind == "duplicate":
        rows.append(copy.deepcopy(rows[0]))
    else:
        rows[0]["id"] = "UNKNOWN-1"
    with pytest.raises(ValueError, match="missing|duplicate|unknown"):
        validator.validate_record(record)


@pytest.mark.parametrize(
    "field,value,reason",
    [
        ("denominator", 25, "denominator"),
        ("total_met", 29, "total_met"),
        ("qual_score", 0.9, "qual_score"),
        ("variant_score", 0.9, "variant_score"),
        ("eligible", False, "eligible"),
        ("denominator", True, "denominator"),
    ],
)
def test_reject_false_summary(validator, field, value, reason):
    record = make_record()
    record["variants"][0][field] = value
    with pytest.raises(ValueError, match=reason):
        validator.validate_record(record)


@pytest.mark.parametrize("value", [float("nan"), float("inf"), -0.1, 1.1, True, "1"])
def test_reject_unbounded_component_score(validator, value):
    record = make_record()
    record["variants"][0]["quant_score"] = value
    with pytest.raises(ValueError, match="finite score"):
        validator.validate_record(record)


def test_reject_wrong_subtotal_and_omitted_dimension(validator):
    record = make_record()
    record["variants"][0]["subtotals"]["Completeness"] = 4
    with pytest.raises(ValueError, match="subtotal/Completeness"):
        validator.validate_record(record)
    del record["variants"][0]["subtotals"]["Completeness"]
    with pytest.raises(ValueError, match="all six dimensions"):
        validator.validate_record(record)


@pytest.mark.parametrize(
    "value", [None, "", "No evidence found: searched all sections"]
)
def test_met_requires_evidence(validator, value):
    record = make_record()
    record["variants"][0]["pass_1"][0]["evidence"] = value
    with pytest.raises(ValueError, match="evidence|MET"):
        validator.validate_record(record)


def test_invariant_disagreement_changes_final_total(validator):
    record = make_record()
    variant = record["variants"][0]
    first = next(row for row in variant["pass_1"] if row["id"] == "INV-5")
    second = next(row for row in variant["pass_2"] if row["id"] == "INV-5")
    second.update(
        verdict="NOT MET", evidence="No evidence found: fixture interaction section"
    )
    resolved = {
        **second,
        "pass_1_evidence": first["evidence"],
        "pass_2_evidence": second["evidence"],
    }
    variant["reconciliation"] = [resolved]
    variant.update(total_met=29, qual_score=29 / 30, variant_score=(1 + 29 / 30) / 2)
    variant["subtotals"]["Invariant & Edge Case Coverage"] = 4
    result = validator.validate_record(record)
    assert result["variants"][0]["total_met"] == 29
    assert result["variants"][0]["invariant_met"] == 4
    assert (
        next(row for row in result["variants"][0]["final"] if row["id"] == "INV-5")[
            "verdict"
        ]
        == "NOT MET"
    )
    variant["reconciliation"] = []
    with pytest.raises(ValueError, match="reconciliation IDs"):
        validator.validate_record(record)


def test_no_reconciliation_of_agreed_criteria(validator):
    record = make_record()
    record["variants"][0]["reconciliation"] = [
        copy.deepcopy(record["variants"][0]["pass_1"][0])
    ]
    with pytest.raises(ValueError, match="reconciliation IDs"):
        validator.validate_record(record)


def test_selection_cannot_bypass_floor(validator):
    ordinary = {key for key in IDS if not key.startswith("INV-")}
    record = make_record(ordinary, {"INV-1"})
    record["selected_base"] = "A"
    with pytest.raises(ValueError, match="selected_base is ineligible"):
        validator.validate_record(record)


@pytest.mark.parametrize(
    "field,value", [("floor_suspended", False), ("floor_warning", None)]
)
def test_all_zero_requires_suspension_warning(validator, field, value):
    record = make_record(set(), set())
    record[field] = value
    with pytest.raises(ValueError, match=field):
        validator.validate_record(record)


@pytest.mark.parametrize("mutation", ["missing", "duplicate"])
def test_canonical_rubric_rejects_missing_or_duplicate_id(
    validator, tmp_path, mutation
):
    text = (ROOT / REL / "refs/scoring-protocol.md").read_text()
    text = text.replace(
        "[INV-5]", "[INV-4]" if mutation == "duplicate" else "[REMOVED]", 1
    )
    path = tmp_path / "rubric.md"
    path.write_text(text)
    with pytest.raises(ValueError, match="duplicate|30 unique"):
        validator.load_rubric(path)


def test_cli_valid_and_rejects_wrong_denominator(tmp_path):
    path = tmp_path / "record.json"
    record = make_record()
    path.write_text(json.dumps(record))
    command = [
        sys.executable,
        "-I",
        str(ROOT / REL / "scripts/validate_scoring.py"),
        str(path),
    ]
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["variants"][0]["qual_score"] == 1.0
    record["variants"][0]["denominator"] = 25
    path.write_text(json.dumps(record))
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    assert result.returncode == 1 and "denominator" in result.stderr


def test_cli_rejects_duplicate_json_keys(tmp_path):
    path = tmp_path / "record.json"
    path.write_text('{"schema":"adversarial-scoring/1","schema":"other"}')
    result = subprocess.run(
        [
            sys.executable,
            "-I",
            str(ROOT / REL / "scripts/validate_scoring.py"),
            str(path),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 1 and "duplicate JSON key" in result.stderr
