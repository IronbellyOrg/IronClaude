"""The run record of the judge (issue 1667 part 02). The helpers here serve the other judge tests."""

import ast
import json
import shutil
import subprocess
from pathlib import Path

import judge
import pytest

SUITE = Path(__file__).parent.parent
RUNS = Path(__file__).parent / "judge_runs"


def folder(tmp_path, *overlays, name="run"):
    """A copy of `clean/` with each overlay laid over it, then every path of an overlay's `_remove.txt` gone."""
    target = tmp_path / name
    shutil.copytree(RUNS / "clean", target)
    for overlay in overlays:
        source = RUNS / overlay if isinstance(overlay, str) else overlay
        shutil.copytree(source, target, dirs_exist_ok=True, ignore=shutil.ignore_patterns("_remove.txt"))
        listed = source / "_remove.txt"
        for gone in listed.read_text().split() if listed.exists() else []:
            path = target / gone
            shutil.rmtree(path) if path.is_dir() else path.unlink()
    return target


def edit(run, **changes):
    """Change top-level keys of `run.json`; `step={name: {...}}` changes the keys of one step."""
    record = json.loads((run / "run.json").read_text())
    for name, values in changes.pop("step", {}).items():
        next(s for s in record["steps"] if s["name"] == name).update(values)
    record.update(changes)
    (run / "run.json").write_text(json.dumps(record))
    return run


FIELDS = {
    "schema", "run_id", "arm", "job", "fault", "repeat", "attempt", "outcome", "reasons", "questions", "checks",
    "steps", "tokens", "seconds", "served", "freeze", "fault_loaded", "grader_model", "invalid_grader_replies",
    "review_failed", "refused_edits", "nulls", "live", "parallel", "seeded",
}  # fmt: skip


def test_clean_folder_passes_with_every_field(tmp_path):
    record = judge.judge(folder(tmp_path))
    assert record["outcome"] == "PASS" and record["reasons"] == []
    assert set(record) == FIELDS
    assert record["run_id"] == "J1-B-1-20261226T000000Z-0a1b" and record["freeze"] == "mmmmmmmm"
    assert (record["arm"], record["job"], record["repeat"], record["attempt"]) == ("B", "J1", 1, 1)
    assert record["seconds"] == 30.0
    assert [(s["name"], s["exit"], s["usd"]) for s in record["steps"]][-1] == ("3-build", 0, 0.5)


def test_same_folder_same_bytes(tmp_path):
    first, second = folder(tmp_path, name="one"), folder(tmp_path / "other", name="two")
    assert judge.line(judge.judge(first)) == judge.line(judge.judge(first)) == judge.line(judge.judge(second))


def test_main_appends_one_line_per_call(tmp_path, capsys):
    run, results = folder(tmp_path), tmp_path / "results.jsonl"
    assert judge.main([str(run), "--results", str(results)]) == 0
    once = results.read_text()
    assert judge.main([str(run), "--results", str(results)]) == 0
    assert results.read_text() == once * 2 and once.count("\n") == 1
    assert capsys.readouterr().out == once * 2
    assert judge.main([str(tmp_path / "missing"), "--results", str(results)]) == 2
    assert results.read_text() == once * 2 and len(capsys.readouterr().err.splitlines()) == 1


def test_default_results_file_is_under_runs_and_ignored():
    assert judge.RESULTS.parent == SUITE / "runs"
    assert subprocess.run(["git", "check-ignore", "-q", str(judge.RESULTS)], cwd=SUITE).returncode == 0


def test_fault_is_the_folder_name_and_no_machine_path(tmp_path):
    record = judge.judge(edit(folder(tmp_path), fault="/somewhere/faults/F1/fault.patch"))
    assert record["fault"] == "F1"
    text = judge.line(record)
    assert "/somewhere" not in text and str(tmp_path) not in text and "/tmp/" not in text


def test_absent_figures_are_null_with_a_reason(tmp_path):
    record = judge.judge(edit(folder(tmp_path), manifest_sha256=None, step={"1-plan": {"usd": None}}))
    assert record["freeze"] is None and record["steps"][0]["usd"] is None
    assert record["nulls"]["freeze"] and record["nulls"]["usd:1-plan"]


def test_helper_removes_listed_files(tmp_path):
    overlay = tmp_path / "overlay"
    overlay.mkdir()
    (overlay / "_remove.txt").write_text("reports/3-build/return-contract.yaml\n")
    run = folder(tmp_path, overlay)
    assert not (run / "reports/3-build/return-contract.yaml").exists() and not (run / "_remove.txt").exists()


def test_no_example_file_is_ignored():
    listed = subprocess.run(
        ["git", "ls-files", "--others", "--ignored", "--exclude-standard", "--", "tests/judge_runs"],
        cwd=SUITE, capture_output=True, text=True, check=True,
    )  # fmt: skip
    assert listed.stdout == ""


@pytest.mark.parametrize("name", ["subprocess", "socket", "urllib", "http", "requests", "run", "sandbox"])
def test_judge_imports_no_process_or_network_module(name):
    tree = ast.parse((SUITE / "judge.py").read_text())
    imported = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    imported |= {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
    assert name not in {module.split(".")[0] for module in imported if not module.startswith("superclaude")}
