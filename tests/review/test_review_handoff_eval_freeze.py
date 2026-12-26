"""Tests for the /sc:handoff eval study freeze.

The package, the study and the private root are all built under ``tmp_path``: real
files are copied, the ones later tasks write (briefs, key schema, analysis plan) are
fixtures, and no real source is edited.
"""

from __future__ import annotations

import ast
import dataclasses
import json
import shutil
from pathlib import Path

import pytest

from superclaude.cli.review.handoff.eval import combos, freeze
from superclaude.cli.review.handoff.roles import Budget

CASE_TEXT = "amber-otter-0001 planted case text"


def _arm(arm_id, kind="panel", line=38):
    provenance = {"report": "report.md", "line": line, "row": "a row"}
    return {"arm_id": arm_id, "kind": kind, "provenance": provenance}


CONTROLS = [
    {"arm_id": c["arm_id"], "kind": "control", "provenance": {"row": c["row"]}}
    for c in combos.CONTROLS
]
ARMS = [_arm("P02"), _arm("X1", "repeat"), *CONTROLS]


@pytest.fixture
def world(tmp_path):
    package, study, private = (tmp_path / n for n in ("package", "study", "private"))
    for rel in freeze.FROZEN_FILES.values():
        target = package / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        source = freeze.PACKAGE_ROOT / rel
        if source.is_file() and "/refs/" not in rel and "key-schema" not in rel:
            shutil.copyfile(source, target)
        else:
            target.write_text(f"fixture {target.name}\n")
    study.mkdir()
    (study / "analysis-plan.md").write_text("thresholds\n")
    _write_arms(study, ARMS)
    case = private / "cases" / "s01"
    case.mkdir(parents=True)
    (case / "log.jsonl").write_text(json.dumps({"text": CASE_TEXT}) + "\n")
    (case / "key.json").write_text(json.dumps({"marker": CASE_TEXT}))
    return study, private, package


def _write_arms(study, arms):
    (study / "arms.json").write_text(json.dumps({"arms": arms}))


def _freeze(world, kind):
    study, private, package = world
    return freeze.freeze_study(study, private, kind, package_root=package)


def _verify(world, kind):
    study, private, package = world
    return freeze.verify_study(study, kind, private, package_root=package)


def _append(path):
    path.write_bytes(path.read_bytes() + b" ")


def _set_budget(world, **values):
    path = world[2] / freeze.FROZEN_FILES[freeze.ROLES_ITEM]
    roles = json.loads(path.read_text())
    roles["budget"] |= values
    path.write_text(json.dumps(roles))


@pytest.mark.parametrize(
    "item",
    [
        "score.py",
        "safety.py",
        "contract.py",
        "credential_scanner.py",
        "briefs/reviewer-brief.md",
        "judge-prompt.md",  # MR 7.6 freezes every brief, the judges' included
        "judge.py",
        "assemble.py",  # part of the rewrite instruction
        "evidence.py",  # the call-validity rules the scorer imports
        "combos.py",  # holds the list of models that are never run
        "chunk-summary.schema.json",
        "cases/s01/log.jsonl",
        "cases/s01/key.json",
        "analysis-plan.md",
        # joined before the final freeze
        "report.py",
        "stats.py",
        "models.py",
        "handoff_cmd.py",
        "accept.py",
        "engine.py",
        "intake.py",
        "chunking.py",
        "facts.py",
        "publish.py",
        "roles.py",
        "runstate.py",
        "policy.py",
        "panel.py",
        "findings.py",
        "findings_v2.py",
        "ledger.py",
        "manifest.py",
        "merge_cmd.py",
        "ledger_cmd.py",
    ],
)
def test_an_edit_after_the_freeze_fails_verify(world, item):
    study, private, package = world
    record = _freeze(world, "final")
    assert _verify(world, "final") == record["root"]
    if item in freeze.FROZEN_FILES:
        path = package / freeze.FROZEN_FILES[item]
    else:
        path = (private if item.startswith("cases/") else study) / item
    _append(path)
    with pytest.raises(freeze.FreezeError, match=item):
        _verify(world, "final")


def test_an_added_case_and_a_missing_brief_fail(world):
    _freeze(world, "final")
    extra = world[1] / "cases" / "s02"
    extra.mkdir()
    (extra / "key.json").write_text("{}")
    with pytest.raises(freeze.FreezeError, match="cases/s02/key.json"):
        _verify(world, "final")
    shutil.rmtree(extra)
    (world[2] / freeze.FROZEN_FILES["briefs/chunk-brief.md"]).unlink()
    with pytest.raises(freeze.FreezeError, match="cannot read briefs/chunk-brief.md"):
        _verify(world, "final")


def test_a_preliminary_freeze_made_before_the_list_grew_still_verifies(
    world, monkeypatch
):
    short = {k: v for k, v in freeze.FROZEN_FILES.items() if k != "accept.py"}
    with monkeypatch.context() as patch:
        patch.setattr(freeze, "FROZEN_FILES", short)
        record = _freeze(world, "preliminary")
    assert _verify(world, "preliminary") == record["root"]
    _append(world[2] / freeze.FROZEN_FILES["score.py"])
    with pytest.raises(freeze.FreezeError, match="score.py"):
        _verify(world, "preliminary")


def test_the_final_freeze_covers_changed_limits(world):
    before = _freeze(world, "preliminary")
    _set_budget(world, a_read=130)
    after = _freeze(world, "final")
    assert before["root"] != after["root"]
    _verify(world, "final")
    with pytest.raises(freeze.FreezeError, match="roles"):
        _verify(world, "preliminary")


def test_changed_default_limits_are_seen(world, monkeypatch):
    _freeze(world, "preliminary")
    lower = dataclasses.replace(Budget(), line_cap=4000)
    monkeypatch.setattr(freeze, "Budget", lambda: lower)
    with pytest.raises(freeze.FreezeError, match="budget-defaults"):
        _verify(world, "preliminary")


def test_post_study_takes_a_new_roles_file_only(world, monkeypatch):
    with pytest.raises(freeze.FreezeError, match="needs the final"):
        _freeze(world, "post-study")
    final = _freeze(world, "final")
    _set_budget(world, a_read=90)
    lower = dataclasses.replace(Budget(), line_cap=4000)
    with monkeypatch.context() as patch:
        patch.setattr(freeze, "Budget", lambda: lower)
        with pytest.raises(freeze.FreezeError, match="budget-defaults"):
            _freeze(world, "post-study")
    post = _freeze(world, "post-study")
    assert post["items"]["roles"] != final["items"]["roles"]
    assert _verify(world, "post-study") == post["root"]


@pytest.mark.parametrize("name", ["score.py", "briefs/assembler-brief.md"])
def test_post_study_refuses_any_other_change(world, name):
    _freeze(world, "final")
    _set_budget(world, a_read=90)
    _append(world[2] / freeze.FROZEN_FILES[name])
    with pytest.raises(freeze.FreezeError, match=f"final freeze: {name}"):
        _freeze(world, "post-study")


def test_a_record_is_never_replaced(world):
    _freeze(world, "final")
    for kind in ("final", "preliminary"):
        with pytest.raises(freeze.FreezeError, match="already holds"):
            _freeze(world, kind)


@pytest.mark.parametrize(
    "arm",
    [
        {"arm_id": "P03", "kind": "panel", "provenance": {"row": "a row"}},
        {"arm_id": "P03", "kind": "panel"},
        {"arm_id": "P03", "kind": "control", "provenance": {"row": "a row"}},
        {"arm_id": "C0", "kind": "control", "provenance": {}},
    ],
)
def test_an_arm_without_provenance_is_refused(world, arm):
    _write_arms(world[0], [_arm("P02"), arm])
    with pytest.raises(freeze.FreezeError, match="no provenance line"):
        _freeze(world, "preliminary")
    assert not (world[0] / freeze.MANIFEST).exists()


def test_the_manifest_holds_hashes_only(world):
    record = _freeze(world, "preliminary")
    text = (world[0] / freeze.MANIFEST).read_text()
    key = (world[1] / freeze.KEY_FILE).read_bytes()
    assert CASE_TEXT not in text and key.hex() not in text
    assert (world[1] / freeze.KEY_FILE).stat().st_mode & 0o777 == 0o600
    values = [*record["items"].values(), record["root"]]
    values += [v for v in record["launchers"].values() if v]
    assert all(len(v) == 64 and set(v) <= set("0123456789abcdef") for v in values)


def test_the_private_root_stays_outside_git(world):
    study, private, package = world
    (private.parent / ".git").mkdir()
    with pytest.raises(freeze.FreezeError, match="outside every git checkout"):
        freeze.freeze_study(study, private, "final", package_root=package)


def test_the_decide_freeze_is_not_imported():
    tree = ast.parse(Path(freeze.__file__).read_text(encoding="utf-8"))
    names = [
        f"{getattr(node, 'module', None)}.{alias.name}"
        for node in ast.walk(tree)
        if isinstance(node, ast.Import | ast.ImportFrom)
        for alias in node.names
    ]
    assert not [n for n in names if "decide" in n]
