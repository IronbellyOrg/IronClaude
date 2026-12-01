"""Shipped-table behavior against the authentic external registry."""

import json
import shutil

from acceptance.estimate.inputs import evidence_root
from tests.skills.test_issue_estimate_apply import (
    _SHIPPED_CONSTANTS,
    _SHIPPED_TABLE,
    _breakdown,
    _classified,
    _cli_args,
    _run,
    _summary_with_type,
    _write_env,
    el,
)


def test_every_class_of_the_shipped_table_is_thin_under_the_shipped_constants(tmp_path):
    root = tmp_path / "checkout"
    registry = root / ".dev/estimation/subsystems.json"
    registry.parent.mkdir(parents=True)
    shutil.copy(evidence_root() / "subsystems.json", registry)
    table = json.loads(_SHIPPED_TABLE.read_text(encoding="utf-8"))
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
        assert result["status"] == "ok" and result["phase"] == 1
        assert result["thin"] is True, (issue_type, word)
        assert result["working_time"] is None and result["projected_hours"] is None
        assert (
            "owner values not set: floor, primary_idle_s, clock_end" in result["basis"]
        )
        assert not result["basis"].startswith("no table")
        assert "p50" not in summary.read_text()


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
    result = json.loads(_run(tmp_path, *args).stdout)
    assert result["thin"] is True and result["projected_hours"] is None
    assert result["working_time"] is None
    assert "owner values not set: floor, primary_idle_s, clock_end" in result["basis"]
