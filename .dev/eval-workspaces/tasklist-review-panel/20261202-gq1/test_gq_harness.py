"""Tests of the G-Q1 harness decisions (issue 1007): what counts as a valid run and how the frozen rule's label is computed.

Run from this folder: `uv run pytest test_gq_harness.py -q` (standard library plus pytest; no Claude process is started).
"""

import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import gq2  # noqa: E402
import gq3  # noqa: E402


def test_importing_the_modules_runs_nothing():
    assert callable(gq2.check_run) and callable(gq3.label)  # an import used to call main() and exit


# ---- gq2.check_run: which runs enter the sample ----


def make_run(tmp_path, *, panel=True, classes=("sonnet", "haiku"), ids=("claude-sonnet-5-5", "claude-haiku-5-5"), complete=2, models=None):
    out = tmp_path / "out"
    (out / "reviewer-cards").mkdir(parents=True, exist_ok=True)
    (out / "REPORT.md").write_text("# report\n")
    for i, c in enumerate(classes, 1):
        (out / "reviewer-cards" / f"reviewer-{i}-card.yaml").write_text(f"reviewer: {i}\ncard: |\n  model_class: {c}\n")
    usage = {i: {"outputTokens": 1} for i in ids}
    (tmp_path / "session.json").write_text(json.dumps([{"type": "result", "modelUsage": usage}]))
    if panel:
        (out / "panel").mkdir()
        (out / "panel" / "manifest.json").write_text(json.dumps({"t2_engine_effective": "panel", "reviewers_complete": complete}))
        models = models or ["claude-sonnet-5-5", "claude-haiku-5-5"]
        (out / "panel" / "resolution.json").write_text(json.dumps({"reviewers": [{"model": m} for m in models]}))
    return tmp_path


def test_a_clean_panel_run_is_valid(tmp_path):
    assert gq2.check_run(make_run(tmp_path), "P", "AP") == ""


def test_the_gateway_model_is_allowed_in_the_session_ids(tmp_path):  # departure 9
    run = make_run(tmp_path, ids=("claude-sonnet-5-5", "claude-haiku-5-5", "claude-opus-5-5", "claude-gw-tier1b"))
    assert gq2.check_run(run, "P", "AP") == ""


def test_an_unpinned_session_model_is_invalid(tmp_path):
    run = make_run(tmp_path, ids=("claude-sonnet-5-5", "some-other-model"))
    assert "outside the pinned set" in gq2.check_run(run, "P", "AP")


def test_the_reviewer_class_is_read_from_a_nested_card(tmp_path):  # departure 8
    assert gq2.check_run(make_run(tmp_path / "ok", classes=("sonnet", "haiku")), "P", "AP") == ""
    assert "wanted exactly sonnet and haiku" in gq2.check_run(make_run(tmp_path / "bad", classes=("sonnet", "sonnet")), "P", "AP")


def test_a_panel_run_with_too_few_completed_reviewers_is_invalid(tmp_path):
    assert "reviewers_complete" in gq2.check_run(make_run(tmp_path, complete=1), "P", "AP")


def test_a_legacy_run_with_a_panel_folder_is_invalid(tmp_path):
    assert "panel/ folder" in gq2.check_run(make_run(tmp_path / "with"), "L", "AL")
    assert gq2.check_run(make_run(tmp_path / "without", panel=False), "L", "AL") == ""


@pytest.mark.parametrize("code", [1, 124, 137, 143])  # error, `timeout`, killed, terminated
def test_an_otherwise_valid_run_whose_process_exited_nonzero_is_invalid(tmp_path, code):  # frozen rule section 4
    run = make_run(tmp_path)
    assert gq2.check_run(run, "P", "AP") == ""  # valid when the exit code is 0 (the default)
    assert gq2.check_run(run, "P", "AP", exit_code=0) == ""
    assert gq2.check_run(run, "P", "AP", exit_code=code) == f"the claude process exited with {code}"


def test_the_command_line_and_the_runner_carry_the_exit_code(tmp_path):
    run = make_run(tmp_path)
    cli = [sys.executable, "-I", str(Path(gq2.__file__)), "check-run", str(run), "P", "AP"]
    ok = subprocess.run([*cli, "0"], capture_output=True, text=True)
    assert (ok.returncode, ok.stdout.strip()) == (0, "VALID")
    bad = subprocess.run([*cli, "124"], capture_output=True, text=True)
    assert (bad.returncode, bad.stdout.strip()) == (1, "INVALID the claude process exited with 124")
    # the runner hands the exit code of the claude process to that check
    runner = (Path(gq2.__file__).parent / "run-set-h.sh").read_text()
    assert 'PY check-run "$R" "$arm" "$SET" "$code"' in runner


def test_a_run_without_a_report_is_invalid(tmp_path):
    run = make_run(tmp_path)
    (run / "out" / "REPORT.md").unlink()
    assert gq2.check_run(run, "P", "AP") == "no REPORT.md"


def test_tracked_changes_are_allowed_only_under_the_memory_folder(tmp_path):  # departure 7
    f = tmp_path / "status.txt"
    f.write_text(" M docs/memory/reflect/x.md\n M src/a.py\n")
    assert gq2.tracked_bad(f) == [" M src/a.py"]
    f.write_text(" M docs/memory/reflect/x.md\n")
    assert gq2.tracked_bad(f) == []


# ---- gq3.label: the frozen rule's section 6 ----

SAME = [2, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 7, 7]


def test_pass_when_panel_is_not_worse_and_the_design_resolved_it():
    legacy = [1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 5, 5, 6]
    panel = [d + 2 for d in legacy]
    assert gq3.label(legacy, panel, 18) == "PASS"


def test_fail_when_the_upper_bound_is_below_zero():
    panel = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3]
    legacy = [d + 6 for d in panel]
    assert gq3.label(legacy, panel, 18) == "FAIL"


def test_inconclusive_when_the_interval_is_wider_than_the_minimum_detectable_effect():
    legacy = [0, 0, 1, 2, 3, 5, 8, 9, 0, 1, 2, 12, 10]
    panel = [0, 1, 1, 3, 4, 6, 9, 0, 1, 2, 3, 11, 10]
    assert gq3.label(legacy, panel, 18) == "inconclusive"


def test_invalid_rows_of_section_6():
    assert gq3.label(SAME, SAME, 0).startswith("INVALID (set B is empty")
    assert "fewer than 13" in gq3.label(SAME[:12], SAME, 18)
    assert "first scheduled run of an arm was invalid twice" in gq3.label(SAME, SAME, 18, ("p01",))


def test_the_first_run_rule_reads_the_run_folders(tmp_path, monkeypatch):
    monkeypatch.setattr(gq3, "G", tmp_path)
    runs = tmp_path / "set-AP" / "runs"
    (runs / "invalid" / "p01-a1").mkdir(parents=True)
    assert gq3.first_run_invalid_twice("AP", "p01") is False  # one invalid attempt only
    (runs / "invalid" / "p01-a2").mkdir()
    assert gq3.first_run_invalid_twice("AP", "p01") is True
    (runs / "p01").mkdir()
    (runs / "p01" / "VALID").write_text("")
    assert gq3.first_run_invalid_twice("AP", "p01") is False  # a counted run is not "invalid twice"
