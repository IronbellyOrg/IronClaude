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


def _validator_module():
    path = ROOT / REL / "scripts/validate_scoring.py"
    spec = importlib.util.spec_from_file_location("scoring_376", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def validator():
    return _validator_module()


def cli_fixture(tmp_path, record):
    """Use the existing record builder and actual renderer, not a second harness."""
    path = tmp_path / "record.json"
    candidates = tmp_path / "candidates.json"
    report = tmp_path / "base-selection.md"
    path.write_text(json.dumps(record))
    candidates.write_text(json.dumps([variant["id"] for variant in record["variants"]]))
    module = _validator_module()
    report.write_text(module.render_report(module.validate_record(record)))
    return [
        sys.executable,
        "-I",
        "-B",
        str(ROOT / REL / "scripts/validate_scoring.py"),
        str(path),
        "--candidates",
        str(candidates),
        "--report",
        str(report),
    ]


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
    command = cli_fixture(tmp_path, record)
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["variants"][0]["qual_score"] == 1.0
    record["variants"][0]["denominator"] = 25
    path.write_text(json.dumps(record))
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    assert result.returncode == 1 and "denominator" in result.stderr


def test_cli_rejects_duplicate_json_keys(tmp_path):
    path = tmp_path / "record.json"
    command = cli_fixture(tmp_path, make_record())
    path.write_text('{"schema":"adversarial-scoring/1","schema":"other"}')
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    assert result.returncode == 1 and "duplicate JSON key" in result.stderr


@pytest.mark.parametrize("count", [2, 3, 10])
def test_complete_original_candidates(validator, count):
    result = validator.validate_record(make_record(*(IDS for _ in range(count))))
    expected = [chr(65 + i) for i in range(count)]
    validator.validate_candidates(result, expected)
    report = validator.render_report(result)
    validator.validate_report(result, report)
    assert all(f"{name} evidence" in report for name in expected)
    assert report.count(" (5 criteria)") == 6
    assert report.index("Edge Case Floor Check") < report.index("Selected base")


@pytest.mark.parametrize("count", [1, 11])
def test_reject_invalid_variant_count(validator, count):
    with pytest.raises(ValueError, match="2-10"):
        validator.validate_record(make_record(*(IDS for _ in range(count))))


@pytest.mark.parametrize(
    "mutation", ["omitted", "reordered", "renamed", "duplicate", "truncated"]
)
def test_original_candidate_identity_boundaries(validator, mutation):
    record = make_record(IDS, IDS, IDS)
    if mutation == "omitted":
        record["variants"].pop()
    elif mutation == "reordered":
        record["variants"].reverse()
    elif mutation == "renamed":
        record["variants"][2]["id"] = "D"
    elif mutation == "duplicate":
        record["variants"][2]["id"] = "A"
    else:
        record["variants"][2]["pass_2"].pop()
    with pytest.raises(
        ValueError, match="candidate|duplicate variant|missing criterion"
    ):
        result = validator.validate_record(record)
        validator.validate_candidates(result, ["A", "B", "C"])


@pytest.mark.parametrize(
    "expected", [None, {}, [], ["A"], ["A", "A"], ["A", " "], ["A", 2]]
)
def test_original_candidate_manifest_is_complete_unique_text(validator, expected):
    with pytest.raises(ValueError, match="candidate|nonempty"):
        validator.validate_candidates(
            validator.validate_record(make_record()), expected
        )


@pytest.mark.parametrize("arm", ["pass_1", "pass_2"])
@pytest.mark.parametrize("key", sorted(IDS))
def test_removing_each_canonical_criterion_fails(validator, arm, key):
    record = make_record()
    record["variants"][0][arm] = [
        row for row in record["variants"][0][arm] if row["id"] != key
    ]
    with pytest.raises(ValueError, match="missing criterion"):
        validator.validate_record(record)


@pytest.mark.parametrize("value", ["UNKNOWN", 0.5, 1, True, None])
@pytest.mark.parametrize("arm", ["pass_1", "pass_2"])
def test_verdicts_remain_binary_text(validator, arm, value):
    record = make_record()
    record["variants"][0][arm][0]["verdict"] = value
    with pytest.raises(ValueError, match="verdict"):
        validator.validate_record(record)


@pytest.mark.parametrize("value", [None, "", " \n", 1])
def test_claims_cannot_be_blank_or_nontext(validator, value):
    record = make_record()
    record["variants"][0]["pass_2"][0]["claim"] = value
    with pytest.raises(ValueError, match="claim"):
        validator.validate_record(record)


def test_not_met_keeps_the_actual_searched_section_record(validator):
    record = make_record(set(), set())
    for variant in record["variants"]:
        for arm in ("pass_1", "pass_2"):
            for row in variant[arm]:
                row["evidence"] = (
                    "No evidence found: searched Findings and Recommendation"
                )
    result = validator.validate_record(record)
    assert all(
        "searched Findings" in row["evidence"]
        for v in result["variants"]
        for row in v["final"]
    )


@pytest.mark.parametrize("field", ["total_met", "denominator", "subtotal"])
@pytest.mark.parametrize("value", [-1, 31, 0.5, True, None, "30"])
def test_counts_reject_false_bounds_and_nonintegers(validator, field, value):
    record = make_record()
    variant = record["variants"][0]
    if field == "subtotal":
        variant["subtotals"]["Completeness"] = value
    else:
        variant[field] = value
    with pytest.raises(ValueError, match="expected integer"):
        validator.validate_record(record)


@pytest.mark.parametrize("value", [-1, 6, 5.0, False, None, "5"])
def test_each_dimension_subtotal_is_an_exact_integer(validator, value):
    for dimension in GROUPS:
        record = make_record()
        record["variants"][0]["subtotals"][dimension] = value
        with pytest.raises(ValueError, match="expected integer"):
            validator.validate_record(record)


@pytest.mark.parametrize("field", ["qual_score", "variant_score"])
@pytest.mark.parametrize("direction", [-1, 1])
def test_documented_precision_boundary(validator, field, direction):
    import math

    ordinary = {key for key in IDS if not key.startswith("INV-")}
    record = make_record(ordinary, {"INV-1"})
    expected = record["variants"][0][field]
    boundary = expected + direction * 1e-9
    inside = math.nextafter(boundary, expected)
    outside = math.nextafter(boundary, math.inf if direction > 0 else -math.inf)
    assert abs(inside - expected) <= 1e-9 < abs(outside - expected)
    record["variants"][0][field] = inside
    validator.validate_record(record)
    record["variants"][0][field] = outside
    with pytest.raises(ValueError, match=field):
        validator.validate_record(record)


def disputed_record(key="INV-1", only_one_invariant=False):
    record = make_record({"INV-1"} if only_one_invariant else IDS, IDS)
    variant = record["variants"][0]
    first = next(row for row in variant["pass_1"] if row["id"] == key)
    second = next(row for row in variant["pass_2"] if row["id"] == key)
    second.update(
        verdict="NOT MET",
        evidence="No evidence found: searched fixture boundary section",
    )
    variant["reconciliation"] = [
        {
            **second,
            "pass_1_evidence": first["evidence"],
            "pass_2_evidence": second["evidence"],
        }
    ]
    dimension = next(
        name for name, prefix in GROUPS.items() if key.startswith(prefix + "-")
    )
    variant["subtotals"][dimension] -= 1
    variant["total_met"] -= 1
    variant["qual_score"] = variant["total_met"] / 30
    variant["variant_score"] = (1 + variant["qual_score"]) / 2
    if only_one_invariant:
        variant["eligible"] = False
        record["selected_base"] = "B"
    return record


def test_reconciliation_can_change_eligibility_not_only_total(validator):
    result = validator.validate_record(disputed_record(only_one_invariant=True))
    assert result["variants"][0]["invariant_met"] == 0
    assert not result["variants"][0]["eligible"]
    assert result["selected_base"] == "B" and not result["floor_suspended"]


def test_noninvariant_disagreement_is_reconciled(validator):
    result = validator.validate_record(disputed_record("COMP-1"))
    assert result["variants"][0]["total_met"] == 29
    assert result["variants"][0]["subtotals"]["Completeness"] == 4


@pytest.mark.parametrize(
    "mutation", ["duplicate", "pass_1_evidence", "pass_2_evidence"]
)
def test_reconciliation_rejects_duplicate_and_false_evidence_copies(
    validator, mutation
):
    record = disputed_record()
    rows = record["variants"][0]["reconciliation"]
    if mutation == "duplicate":
        rows.append(copy.deepcopy(rows[0]))
    else:
        rows[0][mutation] = "A different original pass evidence string"
    with pytest.raises(ValueError, match="duplicate|exact pass_"):
        validator.validate_record(record)


@pytest.mark.parametrize(
    "mutation",
    [
        "denominator",
        "subtotal",
        "score",
        "sixth_group",
        "floor",
        "third_cells",
        "duplicate_block",
        "missing_block",
    ],
)
def test_readable_report_must_match_all_reconciled_scoring_cells(validator, mutation):
    result = validator.validate_record(make_record(IDS, IDS, IDS))
    report = validator.render_report(result)
    validator.validate_report(
        result,
        "# Base selection\n\n"
        + report
        + "\n## Selection rationale\nObserved elsewhere.\n",
    )
    if mutation == "denominator":
        altered = report.replace("| A | 30 | 30 |", "| A | 30 | 25 |", 1)
    elif mutation == "subtotal":
        altered = report.replace("5/5", "4/5", 1)
    elif mutation == "score":
        altered = report.replace(
            "| A | 30 | 30 | 1 | 1 | 1 |", "| A | 30 | 30 | 1 | 1 | 0.9 |", 1
        )
    elif mutation == "sixth_group":
        altered = report.replace(
            "### Invariant & Edge Case Coverage (5 criteria)", "", 1
        )
    elif mutation == "floor":
        altered = report.replace("| A | 5/5 | true |", "", 1)
    elif mutation == "third_cells":
        lines = report.splitlines()
        position = next(
            i for i, line in enumerate(lines) if line.startswith("| COMP-1 |")
        )
        cells = lines[position].strip("|").split("|")
        lines[position] = "|" + "|".join(cells[:-3]) + "|"
        altered = "\n".join(lines) + "\n"
    elif mutation == "duplicate_block":
        altered = report + report
    else:
        altered = "No validated scoring section."
    assert altered != report
    with pytest.raises(ValueError, match="scoring block"):
        validator.validate_report(result, altered)


def test_markdown_cells_keep_evidence_without_html_or_table_injection(validator):
    record = make_record()
    for arm in ("pass_1", "pass_2"):
        record["variants"][0][arm][0]["evidence"] = (
            "quoted | evidence\n<script>not markup</script> & text"
        )
    result = validator.validate_record(record)
    report = validator.render_report(result)
    assert "quoted \\| evidence<br>&lt;script&gt;" in report
    assert "<script>" not in report
    validator.validate_report(result, report)


def test_cli_rejects_stale_report_and_complete_candidate_omission_without_writes(
    tmp_path,
):
    command = cli_fixture(tmp_path, make_record(IDS, IDS, IDS))
    record_path, candidates, report = (
        tmp_path / "record.json",
        tmp_path / "candidates.json",
        tmp_path / "base-selection.md",
    )
    before = {path: path.read_bytes() for path in (record_path, candidates, report)}
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    assert result.returncode == 0, result.stderr
    assert all(path.read_bytes() == value for path, value in before.items())
    report.write_text(
        report.read_text().replace("| A | 30 | 30 |", "| A | 30 | 25 |", 1)
    )
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    assert result.returncode == 1 and "visible scoring block" in result.stderr
    report.write_bytes(before[report])
    record = json.loads(before[record_path])
    record["variants"].pop()
    record_path.write_text(json.dumps(record))
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    assert result.returncode == 1 and "complete original input" in result.stderr


def test_cli_generation_is_separate_from_final_report_gate(tmp_path):
    command = cli_fixture(tmp_path, make_record())
    result = subprocess.run(
        command[:-2] + ["--render-report"], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0 and "BEGIN VALIDATED SCORING" in result.stdout
    assert "--report validation is required" in result.stderr
    result = subprocess.run(command[:-2], capture_output=True, text=True, check=False)
    assert result.returncode == 2 and "--report" in result.stderr


def test_cli_rejects_malformed_json_with_diagnostic(tmp_path):
    command = cli_fixture(tmp_path, make_record())
    (tmp_path / "record.json").write_text("{")
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    assert result.returncode == 1 and "Invalid scoring record" in result.stderr


def test_canonical_meanings_are_unchanged(validator):
    # Regression pin only: production reads the adjacent Markdown, not this list.
    meanings = (
        "Covers all explicit requirements from source input",
        "Addresses edge cases and failure scenarios",
        "Includes dependencies and prerequisites",
        "Defines success/completion criteria",
        "Specifies what is explicitly out of scope",
        "No factual errors or hallucinated claims",
        "Technical approaches are feasible with stated constraints",
        "Terminology used consistently and accurately throughout",
        "No internal contradictions (cross-validated with quantitative IC metric)",
        "Claims supported by evidence or rationale within the document",
        "Logical section ordering (prerequisites before dependents)",
        "Consistent hierarchy depth (no orphaned subsections)",
        "Clear separation of concerns between sections",
        "Navigation aids present (table of contents, cross-references, or index)",
        "Follows conventions of the artifact type",
        'Unambiguous language (no "should consider", "might", "as appropriate")',
        "Concrete rather than abstract (specific actions, not general principles)",
        "Each section has a clear purpose statement or can be summarized in one sentence",
        "Acronyms and domain terms defined on first use",
        "Actionable next steps or decision points clearly identified",
        "Identifies at least 3 risks with probability and impact assessment",
        "Provides mitigation strategy for each identified risk",
        "Addresses failure modes and recovery procedures",
        "Considers external dependencies and their failure scenarios",
        "Includes monitoring or validation mechanism for risk detection",
        "Addresses boundary conditions for collections (empty, single-element, maximum size)",
        "Handles state variable interactions across component boundaries",
        "Identifies guard condition gaps (missing validation, unguarded type assumptions)",
        "Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges)",
        "Considers interaction effects when features or components combine",
    )
    expected = [f"{prefix}-{i}" for prefix in GROUPS.values() for i in range(1, 6)]
    rubric = validator.load_rubric()
    assert list(rubric) == expected
    assert [rubric[key]["criterion"] for key in expected] == list(meanings)


def test_normal_path_requires_original_inputs_and_final_readable_gate():
    skill = (ROOT / REL / "SKILL.md").read_text()
    protocol = (ROOT / REL / "refs/scoring-protocol.md").read_text()
    template = (ROOT / REL / "refs/artifact-templates.md").read_text()
    for text in (skill, protocol, template):
        for required in (
            "candidate-inputs.json",
            "--candidates",
            "--render-report",
            "--report",
        ):
            assert required in text
    assert "never from the later" in protocol
    assert "do not regenerate this manifest" in protocol
    assert "does not judge surrounding prose" in skill
    assert "Never repeat authoritative score cells outside it" in template


def test_real_install_outside_checkout_uses_adjacent_resources(tmp_path):
    import shutil

    import superclaude
    from superclaude.cli.install_skill import install_skill_command

    assert Path(superclaude.__file__).resolve().is_relative_to(ROOT)
    outside = tmp_path / "outside"
    outside.mkdir()
    ok, message = install_skill_command("sc-adversarial-protocol", outside / "skills")
    assert ok, message
    base = outside / "skills/sc-adversarial-protocol"
    for relative in (
        "SKILL.md",
        "scripts/validate_scoring.py",
        "refs/scoring-protocol.md",
        "refs/artifact-templates.md",
    ):
        assert (base / relative).read_bytes() == (ROOT / REL / relative).read_bytes()
    command = cli_fixture(outside, make_record(IDS, IDS, IDS))
    helper = base / "scripts/validate_scoring.py"
    command[3] = str(helper)
    paths = [
        outside / name
        for name in ("record.json", "candidates.json", "base-selection.md")
    ]
    before = {path: path.read_bytes() for path in paths}

    def run(arguments):
        return subprocess.run(
            arguments, cwd=outside, capture_output=True, text=True, timeout=30
        )

    result = run(command)
    assert result.returncode == 0, result.stderr
    assert len(json.loads(result.stdout)["variants"]) == 3
    uv = shutil.which("uv")
    assert uv, "UV is required by this project's test environment"
    result = run(
        [
            uv,
            "run",
            "--offline",
            "--no-managed-python",
            "--no-project",
            "--no-sync",
            "--python",
            sys.executable,
            *command,
        ]
    )
    assert result.returncode == 0, result.stderr
    assert all(path.read_bytes() == content for path, content in before.items())

    # No fallback to this checkout's rubric when the installed sibling is absent/broken.
    reference = base / "refs/scoring-protocol.md"
    original = reference.read_bytes()
    reference.unlink()
    result = run(command)
    assert result.returncode == 1 and "Invalid scoring record" in result.stderr
    reference.write_bytes(original.replace(b"[INV-5]", b"[INV-4]"))
    result = run(command)
    assert result.returncode == 1 and "duplicate rubric ID" in result.stderr
    reference.write_bytes(original)
    helper.unlink()
    assert run(command).returncode != 0


def test_real_consumers_keep_rejected_merge_guards():
    # Static consumer contract, not a claim that a model followed these instructions.
    reflect = (ROOT / "src/superclaude/skills/sc-reflect-protocol/SKILL.md").read_text()
    brainstorm = (
        ROOT / "src/superclaude/skills/sc-brainstorm-protocol/SKILL.md"
    ).read_text()
    assert "Skill sc-adversarial-protocol with" in reflect
    assert "--compare <output>/reviewer-cards/" in reflect
    assert (
        "FAIL if response is unparseable or merged_output_path file does not exist on disk"
        in reflect
    )
    assert "write a MALFORMED audit.log row and REMEDIATE" in reflect
    assert "re-run Wave 3-4 up to 2 additional times" in reflect
    assert "HALT only if it remains MALFORMED after those bounded retries" in reflect
    assert (
        "adversarial_unavailable: true" in reflect
        and "audit.log F-step entry" in reflect
    )
    assert "no synthetic 0.5 fallback" in reflect
    assert "**Invoke**: `Skill sc-adversarial-protocol`" in brainstorm
