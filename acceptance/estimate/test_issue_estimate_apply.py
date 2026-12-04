"""Shipped-table behavior against the authentic external registry."""

import json
import shutil
from decimal import Decimal

from acceptance.estimate.inputs import evidence_root
from tests.skills.test_issue_estimate_apply import (
    _SHIPPED_CONSTANTS,
    _SHIPPED_TABLE,
    _breakdown,
    _classified,
    _cli_args,
    _line,
    _run,
    _summary_with_type,
    _write_env,
    el,
)


def test_every_class_of_the_shipped_table_gets_the_phase_3_headline_under_the_shipped_constants(
    tmp_path,
):
    root = tmp_path / "checkout"
    registry = root / ".dev/estimation/subsystems.json"
    registry.parent.mkdir(parents=True)
    shutil.copy(evidence_root() / "subsystems.json", registry)
    table = json.loads(_SHIPPED_TABLE.read_text(encoding="utf-8"))
    header = table["header"]
    assert header["adopted_arm"] == "class-median"
    idle = el.load_constants(str(_SHIPPED_CONSTANTS))[1]["primary_idle_s"]
    snapshot = f"snapshot {header['snapshot_date']} {header['source_commit'][:7]}"
    family = next(
        f for f in table["families"] if f["class_key"] == el.STRUCTURAL_FAMILY
    )
    cases = [
        (c["issue_type"], c["complexity"])
        for c in family["classes"]
        if isinstance(c["issue_type"], str)
        and c["complexity"] in ("complex", "not-complex")
    ]
    assert cases
    out = tmp_path / "output.md"
    out.write_text(_breakdown(4, 3))
    validated = tmp_path / "validated.json"
    validated.write_text(json.dumps(el.parse_breakdown(out.read_text())))
    shown, thin = [], []
    for issue_type, word in cases:
        summary = tmp_path / "summary.md"
        summary.write_text(_summary_with_type(issue_type))
        classified = tmp_path / "classified.json"
        classified.write_text(json.dumps(_classified(word)))
        result = el.apply_estimate(
            str(summary),
            str(validated),
            str(classified),
            str(_SHIPPED_TABLE),
            str(_SHIPPED_CONSTANTS),
            "IronbellyOrg/IronClaude",
            str(root),
        )
        basis = result["basis"]
        text = summary.read_text()
        effort = _line(text, "Effort estimate")
        assert result["status"] == "ok" and result["phase"] == 3
        assert "owner values not set" not in basis, (issue_type, word)
        assert basis.endswith("; allowance total_share 0"), basis
        assert (result["projected_hours"] is None) == result["thin"], basis
        assert "- Total: 7 hours" in text  # the Total of the pieces is untouched
        rest = basis.removeprefix(
            "no adopted reference class: worker breakdown total; "
        )
        if result["thin"]:
            # no level reaches the floor: the headline is the Total of the pieces
            assert result["working_time"] is None and "p50" not in basis
            assert rest != basis, basis
            assert rest.startswith(("thin evidence ", "no records for class ")), basis
            assert effort == "- Effort estimate: 7 hours"
            assert result["headline"]["source"] == "total"
            thin.append((issue_type, word))
        else:
            # Read the active-hours p50 of the level used from the table itself.
            assert rest == basis and basis.startswith("reference class "), basis
            row_type = issue_type if result["level"] == "exact" else None
            row = next(
                c
                for c in family["classes"]
                if c["issue_type"] == row_type and c["complexity"] == word
            )
            entry = next(e for e in row["by_threshold"] if e["idle_seconds"] == idle)
            p50 = el.format_decimal(Decimal(str(entry["active_hours"]["p50"])))
            assert effort == f"- Effort estimate: {p50} hours"
            assert result["headline"]["source"] == "class_p50"
            assert result["headline"]["hours"] == p50
            shown.append((issue_type, word))
        if not rest.startswith("no records"):
            assert snapshot in basis
    assert shown, "no class of the shipped table reaches the floor"
    assert thin, "every class of the shipped table reaches the floor"


def test_cli_apply_against_the_shipped_files_when_the_real_registry_exists(tmp_path):
    root = tmp_path / "checkout"
    registry = root / ".dev/estimation/subsystems.json"
    registry.parent.mkdir(parents=True)
    shutil.copy(evidence_root() / "subsystems.json", registry)
    env = _write_env(tmp_path)
    args = _cli_args(env)
    for flag, value in (
        ("--table", str(_SHIPPED_TABLE)),
        ("--constants", str(_SHIPPED_CONSTANTS)),
        ("--repo", "IronbellyOrg/IronClaude"),
        ("--root", str(root)),
    ):
        args[args.index(flag) + 1] = value
    header = json.loads(_SHIPPED_TABLE.read_text(encoding="utf-8"))["header"]
    result = json.loads(_run(tmp_path, *args).stdout)
    basis = result["basis"]
    assert result["status"] == "ok" and result["phase"] == 3
    rest = basis.removeprefix("no adopted reference class: worker breakdown total; ")
    assert rest.startswith(("reference class ", "thin evidence ")), basis
    assert f"snapshot {header['snapshot_date']} {header['source_commit'][:7]}" in basis
    assert "owner values not set" not in basis
    assert "allowance total_share 0" in basis
    assert (result["projected_hours"] is None) == result["thin"]
    effort = _line(env.summary.read_text(), "Effort estimate")
    if result["thin"]:  # phase 3: the Total only when no level reaches the floor
        assert rest != basis and effort == "- Effort estimate: 7 hours"
    else:
        assert rest == basis and result["headline"]["source"] == "class_p50"
        assert effort == f"- Effort estimate: {result['headline']['hours']} hours"
