"""iterplan.py driver core: one ITERPLAN line per verb, exit codes, the record log, rulings clearing waves."""

import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

SKILL = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-iteration-plan-protocol"
)
sys.path.insert(0, str(SKILL / "scripts"))
import iterplan  # noqa: E402
from lib import state  # noqa: E402

SAMPLE = Path(__file__).parent / "fixtures" / "team-sample.json"
NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
RULING = [
    "ruling",
    "add",
    "--kind",
    "route",
    "--key",
    "WEB-12",
    "--value",
    "manual",
    "--reason",
    "r",
    "--source",
    "s",
]


@pytest.fixture
def run(tmp_path):
    r = state.create_run(tmp_path / "runs", "Iteration 4", NOW)
    shutil.copy(SAMPLE, r.path / "config.lock.json")
    return r


def drive(capsys, *argv):
    code = iterplan.main(list(argv))
    out = capsys.readouterr().out
    lines = [ln for ln in out.splitlines() if ln.startswith("ITERPLAN ")]
    return code, lines, out


def test_every_verb_prints_exactly_one_iterplan_line(run, capsys):
    for argv in (["ruling", "list"], RULING, ["apply"]):
        code, lines, _ = drive(capsys, *argv, "--run", str(run.path))
        assert len(lines) == 1 and lines[0].startswith("ITERPLAN "), (argv, lines)
    code, lines, _ = drive(capsys)
    assert code == 2 and len(lines) == 1


def test_every_line_of_a_verb_with_a_run_names_the_absolute_run_folder_as_dir(
    run, capsys, monkeypatch
):
    code, lines, _ = drive(capsys, "ruling", "list", "--run", str(run.path))
    assert code == 0 and f" run={run.id}" in lines[0]
    assert f" dir={run.path}" in lines[0] and "dir=~" not in lines[0]
    monkeypatch.setenv(
        "HOME", str(run.path.parent.parent)
    )  # the run sits at <home>/runs/<id>
    code, lines, _ = drive(capsys, "ruling", "list", "--run", f"~/runs/{run.id}")
    assert code == 0 and f" dir={run.path}" in lines[0], lines


def test_an_unknown_verb_a_bad_flag_and_a_missing_run_are_usage_errors(run, capsys):
    code, lines, _ = drive(capsys, "frobnicate")
    assert code == 2 and "E-ITER-USAGE" in lines[0]
    code, lines, _ = drive(capsys, "ruling", "list", "--run", str(run.path), "--bogus")
    assert code == 2 and "E-ITER-USAGE" in lines[0]
    code, lines, _ = drive(capsys, "ruling", "list")
    assert code == 2 and "--run" in lines[0]
    code, lines, _ = drive(
        capsys, "ruling", "list", "--run", str(run.path.parent / "nope")
    )
    assert code == 2 and "E-ITER-USAGE" in lines[0]


def test_a_verb_logs_one_line_to_the_record(run, capsys):
    run.p("record.md").write_text("Status: incomplete\n")
    code, lines, _ = drive(capsys, *RULING, "--run", str(run.path))
    assert code == 0 and "id=R1" in lines[0]
    log = state.record_text(run).splitlines()
    assert log[0] == "Status: incomplete" and " ruling add ok exit=0 " in log[1]
    assert len(log) == 2


def test_a_ruling_clears_the_waves_its_kind_feeds(run, capsys):
    for w in range(0, 9):
        state.end_wave(run, w)
    # `route` feeds the map wave (7): waves 7 and later become unfinished, earlier ones stay
    assert drive(capsys, *RULING, "--run", str(run.path))[0] == 0
    assert state.ended_waves(run) == [0, 1, 2, 3, 4, 5, 6]
    # an unknown kind is refused and moves nothing
    bad = [*RULING]
    bad[3] = "nonsense"
    assert drive(capsys, *bad, "--run", str(run.path))[0] == 2
    assert state.ended_waves(run) == [0, 1, 2, 3, 4, 5, 6]


@pytest.mark.parametrize("error", [FileNotFoundError, KeyError])
def test_an_unexpected_error_is_one_line_and_one_record(
    run, capsys, monkeypatch, error
):
    def boom(ctx):
        raise error("private text")

    monkeypatch.setattr(iterplan.VERBS["ruling list"], "run", boom)
    run.p("record.md").write_text("Status: incomplete\n")
    code, lines, out = drive(capsys, "ruling", "list", "--run", str(run.path))
    assert code == 2 and len(lines) == 1 and "Traceback" not in out
    assert "E-ITER-INTERNAL" in lines[0] and error.__name__ in lines[0]
    assert "private text" not in lines[0]
    assert " ruling list error exit=2 " in state.record_text(run).splitlines()[1]


def test_a_github_answer_that_is_not_json_is_a_failed_read():
    class Html:
        def run(self, args):
            return iterplan.ghmod.Result(0, "<html>", "")

    cfg = {
        "organization": "o",
        "project_number": 1,
        "repositories": [{"key": "web", "repo": "o/r"}],
    }
    g = iterplan.ghmod.Gh(cfg, transport=Html())
    with pytest.raises(iterplan.ghmod.GhError) as caught:
        g.api_json("repos/o/r")
    assert (caught.value.code, caught.value.exit_code) == ("E-ITER-GH-READ", 3)


def test_status_writes_its_line_to_the_record(run, capsys):
    run.p("record.md").write_text("Status: incomplete\n")
    assert drive(capsys, "status", "--run", str(run.path))[0] == 0
    assert drive(capsys, "status", "--final", "--run", str(run.path))[0] == 0
    log = state.record_text(run).splitlines()
    assert log[0] == "Status: complete"
    assert [" status ok exit=0 " in ln for ln in log[1:]] == [True, True]
