"""state.py: the plain run folder, the waves, the plan code, and the stub check."""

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
from lib import state, workers  # noqa: E402

NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)


def make_run(tmp_path):
    return state.create_run(tmp_path / "runs", "Iteration 4", NOW)


def test_slug_is_ascii_hyphenated_capped_and_never_empty():
    assert state.slug("Iteration 4: Ship it!") == "iteration-4-ship-it"
    assert state.slug("") == "iteration" and state.slug("日本語") == "iteration"
    assert len(state.slug("a" * 200)) <= 64


def test_safe_join_refuses_a_path_that_leaves_the_folder(tmp_path):
    assert state.safe_join(tmp_path, "a", "b.txt") == tmp_path.resolve() / "a" / "b.txt"
    for bad in ("../x", "/etc/passwd"):
        with pytest.raises(state.StateError):
            state.safe_join(tmp_path, bad)
    (tmp_path / "link").symlink_to("/tmp")
    with pytest.raises(state.StateError):
        state.safe_join(tmp_path, "link", "x")


def test_create_run_names_the_folder_and_refuses_a_second_one(tmp_path):
    run = make_run(tmp_path)
    assert run.id == "iteration-4-20261212-0600" and run.exists()
    assert state.load_state(run) == {"waves": {}, "approval": None}
    assert state.open_run(run.path).id == run.id
    with pytest.raises(state.StateError):
        make_run(tmp_path)
    with pytest.raises(state.StateError):
        state.open_run(tmp_path / "nowhere")


def test_ending_a_wave_clears_every_later_wave_and_next_wave_names_the_first_open_one(
    tmp_path,
):
    run = make_run(tmp_path)
    assert state.next_wave(run) == 0
    for w in (0, 1, 2, 3, 4, 5):
        state.end_wave(run, w)
    assert state.ended_waves(run) == [0, 1, 2, 3, 4, 5] and state.next_wave(run) == 6
    state.end_wave(run, 3)  # a rebuild of wave 3: later waves are unfinished again
    assert state.ended_waves(run) == [0, 1, 2, 3]
    assert state.ended(run, 3) and not state.ended(run, 4)
    assert state.next_wave(run) == 4
    state.clear_from(run, 1)
    assert state.next_wave(run) == 1


def test_the_plan_code_follows_the_write_plan_and_the_map(tmp_path):
    run = make_run(tmp_path)
    (run.path / "plan").mkdir()
    run.p("apply-plan.tsv").write_text("a\n")
    run.p("plan", "map.json").write_text("{}")
    code = state.plan_code(run)
    assert len(code) == 12 and code == state.plan_code(run)
    run.p("apply-plan.tsv").write_text("b\n")
    changed = state.plan_code(run)
    assert changed != code
    run.p("plan", "map.json").write_text('{"x": 1}')
    assert state.plan_code(run) != changed


def test_the_record_is_a_plain_log(tmp_path):
    run = make_run(tmp_path)
    run.p("record.md").write_text("Status: incomplete\n")
    state.append_record(run, "one line")
    assert state.record_text(run).splitlines() == ["Status: incomplete", "one line"]


def test_a_filled_stub_matches_only_when_nothing_outside_the_markers_changed():
    stub = "Status: incomplete\nTitle: x\nAnswer: {{RF_PLACEHOLDER:a}}\nEnd\n"
    assert workers.matches_stub(stub, stub.replace("{{RF_PLACEHOLDER:a}}", "yes"))
    assert not workers.matches_stub(stub, stub.replace("Title: x", "Title: y"))
    flipped = stub.replace("incomplete", "complete").replace(
        "{{RF_PLACEHOLDER:a}}", "yes"
    )
    assert workers.matches_stub(stub, flipped, flipped_ok=True)
    assert not workers.matches_stub(stub, flipped)


def test_blank_space_next_to_a_marker_is_the_workers_to_shape():
    stub = "Status: incomplete\nQuestions: {{RF_PLACEHOLDER:q}}\nNew:\n<!-- fill -->\nEnd\n"
    many = "Status: incomplete\nQuestions:\n- one\n- two\nNew:\nEnd\n"  # a many-line value under its label; the empty marker removed
    assert workers.matches_stub(stub, many)
    assert not workers.matches_stub(stub, many.replace("End", "Fin"))
