"""Run files are written whole, a verb unfinishes waves before it writes, and one verb at a time holds a run."""

# ruff: noqa: F811 (fixtures imported from the modules that own them)

import os
import threading

import iterplan  # noqa: E402
import pytest
from lib import state, tables  # noqa: E402

from .snapworld import make_run  # noqa: E402
from .test_apply import (  # noqa: E402,F401
    apply_box,
    apply_planned,
    apply_world,
    approve,
    refused,
    verb,
)
from .test_brief import brief_box  # noqa: E402,F401
from .test_driver import RULING, drive, run  # noqa: E402,F401
from .test_pull_and_refresh import drive as run_drive  # noqa: E402
from .test_pull_and_refresh import world as pull_world  # noqa: E402,F401
from .test_review_loop import finding, plan_box, review_round  # noqa: E402,F401
from .test_rulings import approval_line, approvals, built  # noqa: E402
from .test_rulings import approve as ruling_approve  # noqa: E402


def stop(*args, **kwargs):
    raise RuntimeError("stopped")


def end_to(a_run, wave):
    for w in range(wave + 1):
        state.end_wave(a_run, w)


def stop_write_of(monkeypatch, module_attr, name):
    """Make the replacing write of the file called `name` fail; every other write goes through."""
    owner, attr = module_attr
    real = getattr(owner, attr)

    def maybe(path, *args, **kwargs):
        if os.path.basename(str(path)) == name:
            stop()
        return real(path, *args, **kwargs)

    monkeypatch.setattr(owner, attr, maybe)


def test_a_write_stopped_before_the_rename_leaves_the_old_file_whole(
    tmp_path, monkeypatch
):
    target = tmp_path / "facts.json"
    state.write_file(target, "old")
    with monkeypatch.context() as m:
        m.setattr(state.os, "replace", stop)
        with pytest.raises(RuntimeError):
            state.write_file(target, "new")
    assert target.read_text() == "old"
    assert [p.name for p in tmp_path.iterdir()] == ["facts.json"]
    assert target.stat().st_mode & 0o777 == 0o600


def test_a_second_verb_waits_for_the_lock_and_gets_the_next_id(run, capsys):
    done: list = []
    held = state.lock_run(run.path)
    second = threading.Thread(
        target=lambda: done.append(iterplan.main([*RULING, "--run", str(run.path)]))
    )
    second.start()
    second.join(1)
    assert second.is_alive()
    held.close()
    second.join(30)
    assert done == [0]
    assert drive(capsys, *RULING, "--run", str(run.path))[0] == 0
    assert [r["id"] for r in tables.read(run.p("rulings.tsv"))] == ["R1", "R2"]


def test_a_new_review_round_leaves_wave_9_not_ended(plan_box, capsys):
    assert review_round(plan_box, capsys, [finding(grade="minor")])[0] == 0
    plan = plan_box.run.p("PLAN.md")
    plan.write_text(plan.read_text() + "\nNew text.\n")
    assert state.ended(plan_box.run, 9)
    assert plan_box.qa(capsys)[0] == 0
    assert not state.ended(plan_box.run, 9)


@pytest.mark.parametrize("name", ["carryover", "ongoing"])
def test_a_stopped_table_write_leaves_wave_1_not_ended(
    pull_world, tmp_path, monkeypatch, capsys, name
):
    a_run = make_run(tmp_path, pull_world, monkeypatch)
    for step in ("pull", "carryover", "ongoing"):
        assert run_drive(capsys, a_run, step)[0] == 0
    end_to(a_run, 3)
    stop_write_of(monkeypatch, (tables, "write"), f"{name}.tsv")
    assert run_drive(capsys, a_run, name)[0] == 2
    assert not state.ended(a_run, 1) and not state.ended(a_run, 3)


def test_ongoing_with_a_differing_count_leaves_wave_1_not_ended(
    pull_world, tmp_path, monkeypatch, capsys
):
    a_run = make_run(tmp_path, pull_world, monkeypatch)
    for step in ("pull", "carryover", "ongoing"):
        assert run_drive(capsys, a_run, step)[0] == 0
    monkeypatch.setattr(iterplan.snapshot, "ongoing_rows", lambda *a: [])
    assert run_drive(capsys, a_run, "ongoing")[0] == 1
    assert not state.ended(a_run, 1)


def test_a_stopped_ruling_append_leaves_the_fed_waves_not_ended(
    run, capsys, monkeypatch
):
    end_to(run, 8)
    monkeypatch.setattr(tables, "append", stop)
    assert drive(capsys, *RULING, "--run", str(run.path))[0] == 2
    assert state.ended_waves(run) == [0, 1, 2, 3, 4, 5, 6]


def test_a_refused_ruling_row_moves_no_wave(run, capsys):
    end_to(run, 8)
    bad = [*RULING]
    bad[bad.index("--value") + 1] = "two\nlines"
    assert drive(capsys, *bad, "--run", str(run.path))[0] != 0
    assert state.ended_waves(run) == list(range(9))
    assert not run.p("rulings.tsv").exists()


def test_a_failed_repeat_of_apply_leaves_wave_11_not_ended(
    apply_planned, capsys, monkeypatch
):
    approve(apply_planned)
    end_to(apply_planned, 11)
    state.set_approval(apply_planned, "A1")
    monkeypatch.setattr(iterplan.applymod, "board_counts", stop)
    assert verb(capsys, apply_planned, "apply", "--approved", "A1")[0] == 2
    assert not state.ended(apply_planned, 11)
    assert state.ended(apply_planned, 10)
    assert state.load_state(apply_planned)["approval"] == "A1"


def test_a_stopped_approval_append_leaves_wave_10_not_ended(
    brief_box, capsys, monkeypatch
):
    built(brief_box, capsys)
    assert ruling_approve(brief_box, capsys, approval_line(brief_box))[0] == 0
    state.end_wave(brief_box.run, 11)
    monkeypatch.setattr(tables, "append", stop)
    assert ruling_approve(brief_box, capsys, approval_line(brief_box))[0] == 2
    assert not state.ended(brief_box.run, 10)


def test_a_refused_approval_row_moves_no_wave(brief_box, capsys):
    built(brief_box, capsys)
    assert ruling_approve(brief_box, capsys, approval_line(brief_box))[0] == 0
    code, line, _ = ruling_approve(
        brief_box,
        capsys,
        f'"{approval_line(brief_box)}"',
        channel="relay",
        relayed_by="Ann\nLee",
    )
    assert code != 0 and len(approvals(brief_box)) == 1, line
    assert state.ended(brief_box.run, 10)


def test_a_temporary_file_under_handoff_is_not_read(tmp_path):
    a_run = state.create_run(tmp_path / "runs", "Iteration 4", state.utc_now())
    folder = a_run.p("handoff", iterplan.handoffs.FOLDERS[0])
    folder.mkdir(parents=True)
    (folder / "a.md").write_text("kept")
    (folder / ".write-x.tmp").write_text("half")
    assert list(iterplan.handoffs.read_files(a_run)) == [f"handoff/{folder.name}/a.md"]


def test_a_run_given_with_a_tilde_is_locked_too(run, monkeypatch):
    monkeypatch.setenv("HOME", str(run.path.parent))
    held = state.lock_run(f"~/{run.path.name}")
    assert held is not None
    held.close()
