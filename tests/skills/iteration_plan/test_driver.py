"""iterplan.py driver core: one ITERPLAN line per verb, exit codes, the run lock, not-built verbs, receipts, quiet."""

import os
import shutil
import sys
import time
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


@pytest.fixture
def run(tmp_path):
    r = state.create_run(tmp_path / "runs", "Iteration 4", NOW, "s1")
    shutil.copy(SAMPLE, r.path / "config.lock.json")
    return r


def drive(capsys, *argv):
    code = iterplan.main(list(argv))
    out = capsys.readouterr().out
    lines = [ln for ln in out.splitlines() if ln.startswith("ITERPLAN ")]
    return code, lines, out


def test_every_verb_prints_exactly_one_iterplan_line(run, capsys):
    for argv in (
        ["ruling", "list"],
        ["quiet", "config.lock.json"],
        [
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
        ],
        ["nonsense"],
        ["apply"],
        [],
    ):
        code, lines, _ = drive(
            capsys,
            *argv,
            *(
                ["--run", str(run.path), "--session", "s1"]
                if argv and argv[0] != "nonsense"
                else []
            ),
        )
        assert len(lines) == 1, (argv, lines)
        assert lines[0].split()[0] == "ITERPLAN"


def test_a_verb_outside_the_i1_set_exits_2_saying_it_is_not_built_in_this_version(
    run, capsys
):
    code, lines, _ = drive(
        capsys, "build", "handoffs", "--run", str(run.path), "--session", "s1"
    )
    assert (
        code == 2
        and "not-built" in lines[0]
        and "wave 8 not built in this version" in lines[0]
    )
    assert "wave 8 not built in this version" in state.record_text(run).split("\n")
    drive(
        capsys, "build", "handoffs", "--run", str(run.path), "--session", "s1"
    )  # repeat-safe: the line is written once
    assert state.record_text(run).count("wave 8 not built in this version") == 1
    assert "apply" in iterplan.VERBS and "apply" not in iterplan.NOT_BUILT_WAVE
    for verb, wave in (("build handoffs", 8), ("publish-prep", 12)):
        code, lines, _ = drive(
            capsys, *verb.split(), "--run", str(run.path), "--session", "s1"
        )
        assert code == 2 and f"wave {wave} not built in this version" in lines[0]
    assert state.has_unbuilt_line(run, 8) and state.has_unbuilt_line(run, 12)


def test_a_verb_of_no_unbuilt_wave_writes_no_wave_line(run, capsys):
    code, lines, _ = drive(capsys, "prs", "--run", str(run.path), "--session", "s1")
    assert code == 2 and "not built in this version" in lines[0]
    assert "not built in this version" not in state.record_text(run)


def test_every_line_of_a_verb_with_a_run_names_the_absolute_run_folder_as_dir(
    run, capsys, monkeypatch
):
    code, lines, _ = drive(
        capsys, "ruling", "list", "--run", str(run.path), "--session", "s1"
    )
    assert code == 0 and f" run={run.id} " in lines[0] + " "
    assert f" dir={run.path}" in lines[0] and "dir=~" not in lines[0]
    monkeypatch.setenv(
        "HOME", str(run.path.parent.parent)
    )  # the run sits at <home>/runs/<id>
    code, lines, _ = drive(
        capsys, "ruling", "list", "--run", f"~/runs/{run.id}", "--session", "s1"
    )
    assert code == 0 and f" dir={run.path}" in lines[0], lines
    code, lines, _ = drive(
        capsys, "status", "--run", f"~/runs/{run.id}", "--session", "s1"
    )
    assert f" dir={run.path}" in lines[0] and " status" in lines[0], lines


def test_an_unknown_verb_and_a_bad_flag_are_usage_errors(run, capsys):
    code, lines, _ = drive(capsys, "frobnicate")
    assert code == 2 and "E-ITER-USAGE" in lines[0]
    code, lines, _ = drive(
        capsys, "ruling", "list", "--run", str(run.path), "--session", "s1", "--bogus"
    )
    assert code == 2 and "E-ITER-USAGE" in lines[0]
    code, lines, _ = drive(capsys, "ruling", "list")
    assert code == 2 and "--run" in lines[0]
    code, lines, _ = drive(
        capsys, "ruling", "list", "--run", str(run.path.parent / "nope")
    )
    assert code == 2 and "E-ITER-RUN-NOT-FOUND" in lines[0]


def test_a_verb_without_the_lock_exits_4_with_run_locked(run, capsys):
    code, lines, _ = drive(
        capsys, "ruling", "list", "--run", str(run.path), "--session", "someone-else"
    )
    assert code == 4 and "E-ITER-RUN-LOCKED" in lines[0]
    state.release_lock(run)
    code, lines, _ = drive(
        capsys, "ruling", "list", "--run", str(run.path), "--session", "s1"
    )
    assert code == 4 and "E-ITER-RUN-LOCKED" in lines[0]
    code, lines, _ = drive(
        capsys, "ruling", "list", "--run", str(run.path), "--session", "s1"
    )
    assert len(lines) == 1


def test_the_session_comes_from_the_flag_or_the_environment(run, capsys, monkeypatch):
    monkeypatch.setenv("ITERPLAN_SESSION", "s1")
    assert drive(capsys, "ruling", "list", "--run", str(run.path))[0] == 0
    monkeypatch.setenv("ITERPLAN_SESSION", "other")
    assert drive(capsys, "ruling", "list", "--run", str(run.path))[0] == 4
    assert (
        drive(capsys, "ruling", "list", "--run", str(run.path), "--session", "s1")[0]
        == 0
    )


def test_a_stopped_run_refuses_every_verb(run, capsys):
    st = state.load_state(run)
    st["stopped"] = {
        "code": "E-ITER-OVERWRITE-REFUSED",
        "reason": "installed file changed",
    }
    state.save_state(run, st)
    code, lines, _ = drive(
        capsys, "ruling", "list", "--run", str(run.path), "--session", "s1"
    )
    assert code == 4 and "E-ITER-OVERWRITE-REFUSED" in lines[0]


def test_a_done_verb_logs_to_the_record_and_writes_a_hashed_receipt(run, capsys):
    code, lines, _ = drive(
        capsys,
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
        "--run",
        str(run.path),
        "--session",
        "s1",
    )
    assert code == 0 and "id=R1" in lines[0]
    assert " ruling add ok exit=0 " in state.record_text(run)
    rec = state.latest(run, "ruling add")
    assert rec["status"] == "ok" and rec["output_hashes"][
        "rulings.tsv"
    ] == state.sha256_file(run.p("rulings.tsv"))
    assert len(list(run.p("receipts").glob("*ruling-add.json"))) == 1


def test_a_refused_call_also_writes_a_receipt_but_never_moves_a_wave(run, capsys):
    code, lines, _ = drive(
        capsys,
        "ruling",
        "add",
        "--kind",
        "nonsense",
        "--key",
        "WEB-12",
        "--value",
        "auto",
        "--reason",
        "r",
        "--source",
        "s",
        "--run",
        str(run.path),
        "--session",
        "s1",
    )
    assert code == 2 and "E-ITER-RULING-INVALID" in lines[0]
    rec = state.latest(run, "ruling add")
    assert rec["status"] == "error" and rec["wave"] is None and rec["errors"]
    assert " ruling add error exit=2 " in state.record_text(run)


def test_a_refusal_of_a_wave_verb_does_not_undo_that_waves_done_receipt(
    run, capsys, monkeypatch
):
    calls = iter(
        [
            iterplan.Result("ok", 0),
            iterplan.Result("refused", 4, {"code": "E-ITER-NOT-APPROVED"}),
        ]
    )
    monkeypatch.setitem(
        iterplan.VERBS, "select", iterplan.Verb("select", lambda ctx: next(calls), 5)
    )
    drive(capsys, "select", "--run", str(run.path), "--session", "s1")
    drive(capsys, "select", "--run", str(run.path), "--session", "s1")
    assert state.latest(run, "select", 5)["status"] == "ok"
    last = state.latest(run, "select")
    assert (
        last["status"] == "refused"
        and last["wave"] is None
        and last["extra"]["verb_wave"] == 5
    )
    assert state.load_state(run)["waves"]["5"]["status"] == "ok"


def test_a_read_verb_and_a_lock_refusal_follow_the_receipt_rule(run, capsys):
    drive(capsys, "ruling", "list", "--run", str(run.path), "--session", "s1")
    assert state.latest(run, "ruling list")["status"] == "ok"
    n = len(list(run.p("receipts").glob("*")))
    record = state.record_text(run)
    code, _, _ = drive(
        capsys, "ruling", "list", "--run", str(run.path), "--session", "intruder"
    )
    assert code == 4
    assert (
        len(list(run.p("receipts").glob("*"))) == n and state.record_text(run) == record
    )


def test_a_file_a_worker_started_is_refused_without_rebuild_and_backed_up_with_it(
    run, capsys, monkeypatch
):
    from lib import tables

    (run.path / "cards").mkdir()
    (run.path / "cards" / "batch-01.md").write_text("worker text")
    tables.write(
        run.path / "workers.tsv",
        [
            {
                "worker_id": "w1",
                "wave": "2",
                "stub": "cards/batch-01.md",
                "session_id": "s1",
                "started_at": "t",
                "state": "started",
            }
        ],
    )

    def build(ctx):
        ctx.run.p("cards", "batch-01.md").write_text("rebuilt")
        return iterplan.Result("ok", 0, outputs=["cards/batch-01.md"])

    monkeypatch.setitem(
        iterplan.VERBS,
        "prepare",
        iterplan.Verb("prepare", build, 2, writes=("cards/batch-01.md",)),
    )
    args = ("prepare", "--run", str(run.path), "--session", "s1")
    code, lines, _ = drive(capsys, *args)
    assert code == 4 and "E-ITER-OVERWRITE-REFUSED" in lines[0]
    assert run.p("cards", "batch-01.md").read_text() == "worker text"
    code, lines, _ = drive(capsys, *args, "--rebuild")
    assert code == 0
    assert run.p("cards", "batch-01.md").read_text() == "rebuilt"
    assert (
        run.p("backup", "before-prepare-1", "cards", "batch-01.md").read_text()
        == "worker text"
    )
    assert "backup:" in state.record_text(run)
    # a verb without declared outputs takes no --rebuild
    code, lines, _ = drive(
        capsys, "ruling", "list", "--run", str(run.path), "--session", "s1", "--rebuild"
    )
    assert code == 2 and "E-ITER-USAGE" in lines[0]


def test_quiet_reports_the_file_state_through_the_exit_code(run, capsys):
    f = run.p("cards.md")
    f.write_text("x")
    code, lines, _ = drive(
        capsys, "quiet", "cards.md", "--run", str(run.path), "--session", "s1"
    )
    assert code == 1 and "changing" in lines[0]
    old = time.time() - 120
    os.utime(f, (old, old))
    code, lines, _ = drive(
        capsys, "quiet", "cards.md", "--run", str(run.path), "--session", "s1"
    )
    assert code == 0 and "quiet" in lines[0]
    # untouched since a worker started 30 minutes ago (deadline 20): the deadline passed
    started = time.time() - 30 * 60
    os.utime(f, (started - 600, started - 600))
    code, lines, _ = drive(
        capsys,
        "quiet",
        "cards.md",
        "--started-at",
        str(started),
        "--run",
        str(run.path),
        "--session",
        "s1",
    )
    assert code == 1 and "deadline" in lines[0]
    for bad in ("../outside.md", "missing.md"):
        code, lines, _ = drive(
            capsys, "quiet", bad, "--run", str(run.path), "--session", "s1"
        )
        assert code == 2 and "E-ITER-RUN-NOT-FOUND" in lines[0]
