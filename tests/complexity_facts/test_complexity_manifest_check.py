"""The manifest check must fail on a changed input, a group crossing the split and an exposed or answered held case."""

from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "scripts/complexity_manifest_check.py"
spec = importlib.util.spec_from_file_location("complexity_manifest_check", SCRIPT)
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)


def manifest(root: Path) -> dict:
    (root / "packet.md").write_text("evidence")
    case = {"exposed": False, "answered": False}
    return {
        "files": {"packet.md": hashlib.sha256(b"evidence").hexdigest()},
        "cases": [
            {
                **case,
                "id": "a",
                "group": "g1",
                "side": "development",
                "exposed": True,
                "answered": True,
            },
            {**case, "id": "b", "group": "g2", "side": "sealed"},
        ],
    }


def test_a_clean_manifest_passes(tmp_path, capsys):
    path = tmp_path / "manifest.json"
    path.write_text(json.dumps(manifest(tmp_path)))
    assert check.main([str(path)]) == 0
    assert "OK" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("change", "expected"),
    [
        (lambda m: m["files"].update({"packet.md": "0" * 64}), "missing or changed"),
        (lambda m: m["files"].update({"gone.md": "0" * 64}), "missing or changed"),
        (lambda m: m["cases"][1].update(group="g1"), "cross the split"),
        (lambda m: m["cases"][1].update(exposed=True), "are exposed"),
        (lambda m: m["cases"][1].update(answered=True), "already answered"),
        (lambda m: m["cases"][1].update(exposed=None), "are exposed"),
        (lambda m: m["cases"][1].update(id="a"), "listed twice"),
        (lambda m: m["cases"][1].update(side="final"), "unknown side"),
        (lambda m: m.update(cases=[]), "no cases"),
    ],
)
def test_each_broken_manifest_fails(tmp_path, change, expected):
    broken = manifest(tmp_path)
    change(broken)
    assert any(expected in line for line in check.problems(broken, tmp_path))


def test_a_broken_manifest_exits_with_failure(tmp_path, capsys):
    broken = manifest(tmp_path)
    broken["cases"][1]["exposed"] = True
    path = tmp_path / "manifest.json"
    path.write_text(json.dumps(broken))
    assert check.main([str(path)]) == 1
    assert "FAIL" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("change", "expected"),
    [
        (lambda c: c.update(exposed=True), "are exposed"),
        (lambda c: c.update(group="g1"), "cross the split"),
        (lambda c: None, None),
    ],
)
def test_the_out_of_sample_side_is_held_like_the_sealed_side(
    tmp_path, change, expected
):
    m = manifest(tmp_path)
    m["cases"][1]["side"] = "out-of-sample"
    change(m["cases"][1])
    found = check.problems(m, tmp_path)
    assert not found if expected is None else any(expected in line for line in found)
