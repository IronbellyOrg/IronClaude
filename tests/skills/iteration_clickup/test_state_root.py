"""The run folder, locks, iteration key and contract writer ``lib/state.py`` (design sections 5, 6 and 12.3).

Every test works in ``tmp_path``; the real home folder and the real state folders are never read. Each negative
sits beside the case it breaks. A fake clock and host name replace ``_now`` and ``_host`` of the module under test.
"""

import json
import os
import subprocess
from datetime import datetime, timedelta, timezone

import pytest

from .loader import DATA, load_lib

state = load_lib("state")

TEAM = "teamone"
ITER_A = {
    "id": "iter-a",
    "title": "Iteration 4",
    "start": "2027-01-04",
    "end": "2027-01-15",
}
ITER_B = {
    "id": "iter-b",
    "title": "Iteration 5",
    "start": "2027-01-18",
    "end": "2027-01-29",
}
T0 = datetime(2027, 1, 4, 9, 30, 12, tzinfo=timezone.utc)


@pytest.fixture
def root(tmp_path):
    folder = tmp_path / "state"
    folder.mkdir()
    return folder


@pytest.fixture
def clock(monkeypatch):
    """A settable fake clock and host name for the module under test."""
    now = {"t": T0, "host": "host-one"}
    monkeypatch.setattr(state, "_now", lambda: now["t"])
    monkeypatch.setattr(state, "_host", lambda: now["host"])
    return now


def listing(folder):
    return sorted(str(p.relative_to(folder)) for p in folder.rglob("*"))


def index_lines(folder):
    path = folder / "iterations.jsonl"
    return path.read_text(encoding="utf-8").splitlines() if path.exists() else []


def refusal(code, call, *args, **kwargs):
    with pytest.raises(state.StateError) as caught:
        call(*args, **kwargs)
    assert caught.value.code == code
    return caught.value


def start_run(root, key="teamone-iteration-4", **kwargs):
    run_id = state.make_run_id(root, key)
    return state.new_run(root, key, run_id, **kwargs)


# ---------------------------------------------------------------- error codes
def test_every_code_the_module_raises_is_in_the_data_file_with_its_exit():
    table = {
        c["code"]: c
        for c in json.loads((DATA / "error-codes.json").read_text())["codes"]
    }
    assert set(state.CODES) <= set(table)
    for code in state.CODES:
        assert state.StateError(code, "x").exit_code == table[code]["exit"]


def test_an_unknown_code_is_refused_by_the_error_class():
    with pytest.raises(ValueError):
        state.StateError("E-CLK-MADE-UP", "x")


# ---------------------------------------------------------------- slug and sha256
@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Iteration 4", "iteration-4"),
        ("  --Hello,   World!! ", "hello-world"),
        ("Café séance", "caf-s-ance"),
        ("a" * 60, "a" * 48),
        ("ab " * 20, "ab-" * 15 + "ab"),  # cut at 48 leaves a hyphen: trimmed again
    ],
)
def test_slug(text, expected):
    assert state.slug(text) == expected
    assert len(state.slug(text)) <= 48


def test_slug_of_only_symbols_is_empty_and_makes_no_key(root):
    assert state.slug("*** !!! ###") == ""
    odd = dict(ITER_A, title="*** !!! ###")
    error = refusal("E-CLK-PLAN-SHAPE", state.iteration_key, root, odd, TEAM)
    assert error.exit_code == 2
    assert listing(root) == []


def test_sha256_matches_known_value(tmp_path):
    path = tmp_path / "f.txt"
    path.write_bytes(b"abc")
    assert (
        state.sha256(path)
        == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    )


# ---------------------------------------------------------------- run id and run folder
def test_run_id_is_utc_and_the_same_minute_gets_the_lowest_free_number(root):
    key = "teamone-iteration-4"
    plus_two = datetime(2027, 1, 4, 11, 30, 59, tzinfo=timezone(timedelta(hours=2)))
    first = state.make_run_id(root, key, plus_two)
    assert first == "icu-teamone-iteration-4-20270104-0930"
    state.new_run(root, key, first)
    second = state.make_run_id(root, key, plus_two)
    assert second == first + "-2"
    state.new_run(root, key, second)
    assert state.make_run_id(root, key, plus_two) == first + "-3"
    # another minute is a fresh base, and the first number is free again
    assert state.make_run_id(root, key, plus_two + timedelta(minutes=1)).endswith(
        "-20270104-0931"
    )


def test_a_run_id_that_exists_is_refused_not_reused(root):
    key = "teamone-iteration-4"
    run_id = state.make_run_id(root, key, T0)
    run_dir = state.new_run(root, key, run_id)
    (run_dir / "marker").write_text("kept")
    refusal("E-CLK-RUN-LOCKED", state.new_run, root, key, run_id)
    assert (run_dir / "marker").read_text() == "kept"


def test_a_naive_time_and_a_bad_id_are_refused(root):
    with pytest.raises(ValueError):
        state.make_run_id(root, "teamone-iteration-4", datetime(2027, 1, 4, 9, 30))
    with pytest.raises(ValueError):
        state.new_run(root, "teamone-iteration-4", "icu-other-key-20270104-0930")
    with pytest.raises(ValueError):
        state.new_run(root, "_probe", "icu-_probe-20270104-0930")


def test_new_run_makes_the_folder_stub_and_first_state(root, clock):
    run_dir = start_run(root, form="plan-run", plan_hash="h1")
    assert (
        run_dir
        == root
        / "teamone-iteration-4"
        / "runs"
        / "icu-teamone-iteration-4-20270104-0930"
    )
    for sub in ("inputs", "live", "prompts", "status"):
        assert (run_dir / sub).is_dir()
    assert (run_dir / "record.md").read_text().splitlines()[0] == "Status: incomplete"
    data = json.loads((run_dir / "state.json").read_text())
    assert data["v"] == 1 and data["gen"] == 1 and data["steps"] == {}
    assert (
        data["form"] == "plan-run"
        and data["plan_hash"] == "h1"
        and data["stop"] is None
    )
    assert data["codes"] == {"push": None, "rollover": None, "handmade": None}


def test_new_run_refuses_a_state_root_that_is_not_a_folder(tmp_path):
    error = refusal(
        "E-CLK-STATE-INVALID",
        state.new_run,
        tmp_path / "nope",
        "teamone-iteration-4",
        "icu-teamone-iteration-4-20270104-0930",
    )
    assert error.exit_code == 4
    assert not (tmp_path / "nope").exists()


# ---------------------------------------------------------------- the state root check
def test_state_root_check_accepts_a_plain_writable_folder(root):
    assert state.check_state_root(root) == root.resolve()


def test_state_root_check_refuses_missing_relative_and_file(tmp_path):
    refusal("E-CLK-STATE-INVALID", state.check_state_root, tmp_path / "missing")
    refusal("E-CLK-STATE-INVALID", state.check_state_root, "relative/state")
    plain = tmp_path / "plain"
    plain.write_text("x")
    refusal("E-CLK-STATE-INVALID", state.check_state_root, plain)


@pytest.mark.skipif(os.geteuid() == 0, reason="root can write to any folder")
def test_state_root_check_refuses_a_folder_that_cannot_be_written(tmp_path):
    folder = tmp_path / "closed"
    folder.mkdir()
    folder.chmod(0o500)
    try:
        refusal("E-CLK-STATE-INVALID", state.check_state_root, folder)
    finally:
        folder.chmod(0o700)


def test_state_root_inside_a_git_checkout_is_refused(tmp_path):
    checkout = tmp_path / "checkout"
    inner = checkout / "deep" / "state"
    inner.mkdir(parents=True)
    subprocess.run(
        ["git", "init", "-q", str(checkout)], check=True, capture_output=True
    )
    error = refusal("E-CLK-STATE-INVALID", state.check_state_root, inner)
    assert "git checkout" in error.message
    refusal("E-CLK-STATE-INVALID", state.check_state_root, checkout)
    outside = tmp_path / "outside"
    outside.mkdir()
    assert state.check_state_root(outside) == outside.resolve()


def test_a_git_file_as_in_a_linked_worktree_also_counts(tmp_path):
    checkout = tmp_path / "linked"
    inner = checkout / "state"
    inner.mkdir(parents=True)
    (checkout / ".git").write_text("gitdir: /elsewhere\n")
    refusal("E-CLK-STATE-INVALID", state.check_state_root, inner)


# ---------------------------------------------------------------- iteration key
def test_a_new_iteration_gets_team_slug_and_title_and_one_index_line(root, clock):
    assert state.iteration_key(root, ITER_A, TEAM) == "teamone-iteration-4"
    (line,) = index_lines(root)
    entry = json.loads(line)
    assert (
        entry["v"] == 1 and entry["ev"] == "new" and entry["iteration_id"] == "iter-a"
    )
    assert entry["key"] == "teamone-iteration-4" and entry["start"] == "2027-01-04"
    assert (
        entry["at"] == "2027-01-04T09:30:12Z"
        and entry["handoff"] is None
        and entry["run"] is None
    )


def test_a_known_iteration_id_keeps_its_key_after_a_title_change(root):
    first = state.iteration_key(root, ITER_A, TEAM)
    renamed = dict(ITER_A, title="Something else entirely")
    assert state.iteration_key(root, renamed, TEAM) == first
    assert len(index_lines(root)) == 1


def test_a_key_bound_to_another_id_is_the_wait_with_no_run_folder_and_no_index_line(
    root,
):
    state.iteration_key(root, ITER_A, TEAM)
    before = (listing(root), index_lines(root))
    twin = dict(
        ITER_A, id="iter-twin", start="2027-02-01", end="2027-02-12"
    )  # same title, other dates
    error = refusal("E-CLK-ITERATION-KEY", state.iteration_key, root, twin, TEAM)
    assert error.exit_code == 5
    assert error.detail["found"]["iteration_id"] == "iter-a"
    assert error.detail["ruling"] == "iteration-key iter-twin teamone-iteration-4"
    assert (listing(root), index_lines(root)) == before


def test_another_id_with_the_same_dates_is_the_wait_too(root):
    state.iteration_key(root, ITER_A, TEAM)
    before = (listing(root), index_lines(root))
    same_dates = dict(ITER_A, id="iter-recreated", title="A different title")
    error = refusal("E-CLK-ITERATION-KEY", state.iteration_key, root, same_dates, TEAM)
    assert error.detail["found"]["key"] == "teamone-iteration-4"
    assert (listing(root), index_lines(root)) == before


def test_the_same_start_sent_again_with_the_ruling_binds_the_key(root, clock):
    state.iteration_key(root, ITER_A, TEAM)
    recreated = dict(ITER_A, id="iter-recreated")
    error = refusal("E-CLK-ITERATION-KEY", state.iteration_key, root, recreated, TEAM)
    ruling = {
        "line": error.detail["ruling"],
        "quoted": "yes, same iteration, keep the old key",
        "channel": "chat",
        "relayed_by": "",
        "by": "robin",
    }
    assert (
        state.iteration_key(root, recreated, TEAM, ruling=ruling)
        == "teamone-iteration-4"
    )
    entry = json.loads(index_lines(root)[-1])
    assert entry["ev"] == "iteration-key" and entry["iteration_id"] == "iter-recreated"
    assert entry["quoted"] == "yes, same iteration, keep the old key"
    assert (entry["channel"], entry["by"], entry["relayed_by"]) == (
        "chat",
        "robin",
        None,
    )
    # the binding stands: the id keeps the key, with no ruling needed and no new line
    assert state.iteration_key(root, recreated, TEAM) == "teamone-iteration-4"
    assert len(index_lines(root)) == 2


@pytest.mark.parametrize(
    "change",
    [
        {
            "line": "iteration-key other-id teamone-iteration-4"
        },  # a ruling for another iteration
        {
            "line": "iteration-key iter-recreated teamone-never-made"
        },  # a key no iteration has
        {"line": "iteration-key iter-recreated teamone-iteration-4 now"},  # not exact
        {"channel": "dashboard"},  # a channel that is not allowed yet
        {"channel": "relay", "relayed_by": ""},  # a relay with no coordinator name
        {"quoted": "  "},  # no quoted words
    ],
)
def test_a_ruling_that_is_not_exact_is_refused_and_writes_nothing(root, change):
    state.iteration_key(root, ITER_A, TEAM)
    before = index_lines(root)
    good = {
        "line": "iteration-key iter-recreated teamone-iteration-4",
        "quoted": "yes",
        "channel": "chat",
        "relayed_by": "",
        "by": "robin",
    }
    recreated = dict(ITER_A, id="iter-recreated")
    assert (
        state.iteration_key(root, recreated, TEAM, ruling=good) == "teamone-iteration-4"
    )  # the passing case
    (root / "iterations.jsonl").write_text("\n".join(before) + "\n")  # undo it
    refusal(
        "E-CLK-APPROVAL-REFUSED",
        state.iteration_key,
        root,
        recreated,
        TEAM,
        ruling=dict(good, **change),
    )
    assert index_lines(root) == before


def test_a_bad_iteration_is_a_plan_shape_error_and_writes_nothing(root):
    for bad in (
        dict(ITER_A, id=""),
        dict(ITER_A, start="soon"),
        dict(ITER_A, start="2027-02-30"),
        dict(ITER_A, start="2027-01-20", end="2027-01-10"),
    ):
        refusal("E-CLK-PLAN-SHAPE", state.iteration_key, root, bad, TEAM)
    assert listing(root) == []


def test_an_unreadable_index_is_state_invalid(root):
    (root / "iterations.jsonl").write_text('{"v": 1, "ev": "new"}\n')
    refusal("E-CLK-STATE-INVALID", state.iteration_key, root, ITER_A, TEAM)
    (root / "iterations.jsonl").write_text("not json\n")
    refusal("E-CLK-STATE-INVALID", state.read_index, root)


# ---------------------------------------------------------------- previous iteration
def add_mapping(root, key, text=None):
    folder = root / key
    folder.mkdir(exist_ok=True)
    body = (
        text
        if text is not None
        else json.dumps({"schema": "iteration-clickup-map/1", "items": []})
    )
    (folder / "mapping.json").write_text(body)


def test_the_previous_iteration_is_found_by_dates(root):
    third = dict(id="iter-c", title="Iteration 6", start="2027-02-01", end="2027-02-12")
    for it in (ITER_A, ITER_B, third):
        state.iteration_key(root, it, TEAM)
        add_mapping(root, f"teamone-{state.slug(it['title'])}")
    found = state.previous_iteration(root, "2027-02-01")
    assert (found["from"], found["iteration_id"], found["key"]) == (
        "index",
        "iter-b",
        "teamone-iteration-5",
    )
    assert state.previous_iteration(root, "2027-01-18")["iteration_id"] == "iter-a"
    assert (
        state.previous_iteration(root, "2027-01-04") is None
    )  # nothing earlier: not named
    assert (
        state.previous_iteration(root, "2027-01-15") is None
    )  # an end on the start day is not before it


def test_previous_none_is_recorded_and_needs_no_mapping(root):
    state.iteration_key(root, ITER_A, TEAM)  # an earlier entry exists, with no mapping
    assert state.previous_iteration(root, "2027-02-01", previous="none") == {
        "from": "none",
        "iteration_id": None,
        "key": None,
        "title": None,
    }
    refusal(
        "E-CLK-PREVIOUS-MISSING", state.previous_iteration, root, "2027-02-01"
    )  # the same start, unnamed


def test_a_previous_handoff_folder_is_matched_against_the_index(root):
    state.iteration_key(root, dict(ITER_A, handoff="/handoffs/it4"), TEAM)
    add_mapping(root, "teamone-iteration-4")
    found = state.previous_iteration(root, "2027-02-01", previous="/handoffs/it4/")
    assert (found["from"], found["key"]) == ("flag", "teamone-iteration-4")
    refusal(
        "E-CLK-PREVIOUS-MISSING",
        state.previous_iteration,
        root,
        "2027-02-01",
        previous="/handoffs/unknown",
    )


def test_an_unreadable_mapping_is_state_invalid_for_that_iteration_only(root):
    state.iteration_key(root, ITER_A, TEAM)
    state.iteration_key(root, ITER_B, TEAM)
    add_mapping(root, "teamone-iteration-4", text="{not json")
    add_mapping(root, "teamone-iteration-5")
    error = refusal("E-CLK-STATE-INVALID", state.previous_iteration, root, "2027-01-18")
    assert error.iteration == "teamone-iteration-4"
    # the other iteration still reads, and keys are still assigned
    assert state.previous_iteration(root, "2027-02-01")["key"] == "teamone-iteration-5"
    third = dict(id="iter-c", title="Iteration 6", start="2027-02-01", end="2027-02-12")
    assert state.iteration_key(root, third, TEAM) == "teamone-iteration-6"
    add_mapping(root, "teamone-iteration-4", text=json.dumps({"schema": "another/1"}))
    refusal("E-CLK-STATE-INVALID", state.previous_iteration, root, "2027-01-18")


# ---------------------------------------------------------------- locks
def test_a_held_writer_lock_refuses_a_second_writer_and_is_never_removed_for_its_age(
    root, clock
):
    lock_path = root / "writer.lock"
    with state.writer_lock(root, "run-one", "intake"):
        held = json.loads(lock_path.read_text())
        assert held == {
            "host": "host-one",
            "run": "run-one",
            "started": "2027-01-04T09:30:12Z",
            "verb": "intake",
        }
        clock["t"] = T0 + timedelta(days=400)  # a long fake age
        os.utime(lock_path, (0, 0))  # and an old file time
        clock["host"] = "host-two"
        error = refusal(
            "E-CLK-RUN-LOCKED", state.writer_lock(root, "run-two", "derive").__enter__
        )
        assert error.exit_code == 4 and "intake" in error.message
        assert json.loads(lock_path.read_text()) == held  # still the first writer's
    assert not lock_path.exists()  # released by its own verb
    with state.writer_lock(root, "run-two", "derive"):  # and now free
        assert lock_path.exists()


def test_the_writer_lock_is_released_after_a_failure(root):
    with pytest.raises(RuntimeError):
        with state.writer_lock(root, "run-one", "derive"):
            raise RuntimeError("boom")
    assert not (root / "writer.lock").exists()


def test_a_verb_releases_only_a_lock_with_its_own_host_and_started(root, clock):
    path = root / "writer.lock"
    mine = state.lock(path, {"run": "r", "verb": "intake"})
    assert state.release(path, dict(mine, host="host-other")) is False
    assert state.release(path, dict(mine, started="2027-01-04T09:30:13Z")) is False
    assert path.exists()
    assert state.release(path, mine) is True
    assert state.release(path, mine) is False  # already gone


def test_an_unreadable_lock_still_blocks_and_is_not_released(root):
    path = root / "writer.lock"
    path.write_text("")
    refusal("E-CLK-RUN-LOCKED", state.lock, path, {"run": "r", "verb": "intake"})
    assert state.release(path, {"host": "h", "started": "s"}) is False
    assert path.exists()


def test_a_lock_in_a_missing_folder_is_state_invalid(tmp_path):
    refusal(
        "E-CLK-STATE-INVALID",
        state.lock,
        tmp_path / "nowhere" / "writer.lock",
        {"run": None, "verb": "x"},
    )


def test_the_run_lock_is_exclusive_and_records_its_form(root, clock):
    run_dir = start_run(root)
    owner = state.lock(
        run_dir / "run.lock", {"run": "r", "verb": "intake", "form": "plan-run"}
    )
    assert json.loads((run_dir / "run.lock").read_text())["form"] == "plan-run"
    refusal(
        "E-CLK-RUN-LOCKED",
        state.lock,
        run_dir / "run.lock",
        {"run": "r", "verb": "read", "form": "resume"},
    )
    assert state.release(run_dir / "run.lock", owner)


def test_take_over_moves_both_locks_and_records_the_quoted_words(root, clock):
    run_dir = start_run(root)
    run_id = run_dir.name
    state.lock(
        run_dir / "run.lock", {"run": run_id, "verb": "read", "form": "plan-run"}
    )
    state.lock(root / "writer.lock", {"run": run_id, "verb": "derive"})
    clock["host"], clock["t"] = "host-new", T0 + timedelta(hours=3)
    owner = state.take_over(run_dir, 'the old session died, "take it"')
    run_lock = json.loads((run_dir / "run.lock").read_text())
    writer = json.loads((root / "writer.lock").read_text())
    for held in (run_lock, writer):
        assert (held["host"], held["started"], held["verb"]) == (
            "host-new",
            "2027-01-04T12:30:12Z",
            "take-over",
        )
    assert run_lock["form"] == "resume" and writer.get("form") is None
    assert state.release(root / "writer.lock", owner) and state.release(
        run_dir / "run.lock", owner
    )
    last = (run_dir / "record.md").read_text().splitlines()[-1]
    assert "take-over moved=run.lock,writer.lock" in last
    assert json.dumps('the old session died, "take it"') in last


def test_take_over_leaves_a_writer_lock_of_another_run_alone(root, clock):
    run_dir = start_run(root)
    state.lock(
        run_dir / "run.lock", {"run": run_dir.name, "verb": "read", "form": "plan-run"}
    )
    state.lock(
        root / "writer.lock", {"run": "icu-other-run-20270104-0930", "verb": "intake"}
    )
    before = (root / "writer.lock").read_text()
    clock["host"] = "host-new"
    state.take_over(run_dir, "quoted words")
    assert (root / "writer.lock").read_text() == before
    assert "moved=run.lock " in (run_dir / "record.md").read_text().splitlines()[-1]


def test_take_over_needs_quoted_words(root):
    run_dir = start_run(root)
    with pytest.raises(ValueError):
        state.take_over(run_dir, "   ")


# ---------------------------------------------------------------- record and stale
def make_inputs(run_dir):
    (run_dir / "inputs" / "plan-projection.json").write_text("plan one")
    (run_dir / "live" / "clickup-1.json").write_text("live one")
    (run_dir / "desired.json").write_text("desired one")
    (run_dir / "texts.md").write_text("texts one")
    (run_dir / "preview.json").write_text("preview one")


def record_all(run_dir):
    make_inputs(run_dir)
    state.record(run_dir, "intake", [], ["inputs/plan-projection.json"], "ok")
    state.record(
        run_dir, "read", ["inputs/plan-projection.json"], ["live/clickup-1.json"], "ok"
    )
    state.record(run_dir, "derive", ["live/clickup-1.json"], ["desired.json"], "ok")
    state.record(run_dir, "texts", ["desired.json"], ["texts.md"], "ok")
    state.record(
        run_dir, "preview", ["desired.json", "texts.md"], ["preview.json"], "ok"
    )
    state.record(run_dir, "finish", ["preview.json"], ["result.md"], "ok")


def test_record_appends_a_line_and_the_hashes_and_step_end(root, clock):
    run_dir = start_run(root)
    make_inputs(run_dir)
    state.record(
        run_dir, "read", ["inputs/plan-projection.json"], ["live/clickup-1.json"], "ok"
    )
    data = json.loads((run_dir / "state.json").read_text())
    assert data["steps"]["S1"] == {
        "ended": True,
        "at": "2027-01-04T09:30:12Z",
        "inputs": {
            "inputs/plan-projection.json": state.sha256(
                run_dir / "inputs/plan-projection.json"
            )
        },
        "outputs": {
            "live/clickup-1.json": state.sha256(run_dir / "live/clickup-1.json")
        },
    }
    lines = (run_dir / "record.md").read_text().splitlines()
    assert lines[0] == "Status: incomplete"
    assert lines[-1] == "2027-01-04T09:30:12Z read ok step=S1"


def test_a_verb_that_does_not_end_leaves_its_step_unfinished_and_two_verbs_of_a_step_merge(
    root,
):
    run_dir = start_run(root)
    make_inputs(run_dir)
    state.record(run_dir, "intake", [], ["inputs/plan-projection.json"], "ok")
    state.record(
        run_dir, "import", ["desired.json"], [], "stop"
    )  # S0's second verb fails
    step = json.loads((run_dir / "state.json").read_text())["steps"]["S0"]
    assert step["ended"] is False
    assert set(step["outputs"]) == {"inputs/plan-projection.json"} and set(
        step["inputs"]
    ) == {"desired.json"}
    assert state.stale(run_dir) == "S0"


def test_a_verb_with_no_step_writes_only_the_record_line(root):
    run_dir = start_run(root)
    before = (run_dir / "state.json").read_text()
    state.record(run_dir, "status", [], [], "ok")
    assert (run_dir / "state.json").read_text() == before
    assert (run_dir / "record.md").read_text().splitlines()[-1].endswith("status ok")


def test_a_path_outside_the_run_folder_is_recorded_whole_and_a_missing_file_as_absent(
    root, tmp_path
):
    run_dir = start_run(root)
    outside = tmp_path / "rulings.tsv"
    outside.write_text("x")
    state.record(run_dir, "derive", [outside, "desired.json"], [], "ok")
    inputs = json.loads((run_dir / "state.json").read_text())["steps"]["S2"]["inputs"]
    assert inputs == {str(outside): state.sha256(outside), "desired.json": "absent"}


def test_a_finished_plan_run_start_is_current_and_an_unfinished_one_names_its_next_step(
    root,
):
    run_dir = start_run(root)
    assert state.stale(run_dir) == "S0"  # nothing recorded yet
    record_all(run_dir)
    assert state.stale(run_dir) is None and state.stale(run_dir, every=True) == []
    state_file = json.loads((run_dir / "state.json").read_text())
    del state_file["steps"]["S9"]
    (run_dir / "state.json").write_text(json.dumps(state_file))
    assert state.stale(run_dir) == "S9"  # S0 to S4 ended, finish has not


def test_a_changed_input_hash_marks_that_step_and_every_later_one_stale(root):
    run_dir = start_run(root)
    record_all(run_dir)
    (run_dir / "desired.json").write_text(
        "desired two"
    )  # the input of S3 and S4, the output of S2
    assert state.stale(run_dir) == "S3"
    assert state.stale(run_dir, every=True) == ["S3", "S4", "S9"]
    (run_dir / "live" / "clickup-1.json").write_text(
        "live two"
    )  # the input of S2: now earlier
    assert state.stale(run_dir) == "S2"
    assert state.stale(run_dir, every=True) == ["S2", "S3", "S4", "S9"]


def test_a_removed_input_counts_as_changed(root):
    run_dir = start_run(root)
    record_all(run_dir)
    (run_dir / "texts.md").unlink()
    assert state.stale(run_dir) == "S4"


def test_a_refresh_marks_s1_and_every_later_step_stale_and_raises_the_generation(root):
    run_dir = start_run(root)
    record_all(run_dir)
    assert state.stale(run_dir) is None
    state.record(run_dir, "resume", [], [], "refresh")
    assert state.stale(run_dir) == "S1"
    assert state.stale(run_dir, every=True) == ["S1", "S2", "S3", "S4", "S9"]
    data = json.loads((run_dir / "state.json").read_text())
    assert data["gen"] == 2 and data["steps"]["S0"]["ended"] is True
    state.record(
        run_dir, "read", [], ["live/clickup-1.json"], "ok"
    )  # S1 ends again: the next is S2
    assert state.stale(run_dir) == "S2"


def test_an_unreadable_state_file_is_state_invalid(root):
    run_dir = start_run(root)
    (run_dir / "state.json").write_text("[]")
    refusal("E-CLK-STATE-INVALID", state.stale, run_dir)
    refusal("E-CLK-STATE-INVALID", state.record, run_dir, "read", [], [], "ok")


# ---------------------------------------------------------------- rulings.tsv
HEADER = "\t".join(state.RULINGS_HEADER)


def test_rulings_are_read_with_their_line_numbers_and_escapes(root):
    folder = root / "teamone-iteration-4"
    folder.mkdir()
    row1 = "\t".join(
        [
            "2027-01-04T10:12:40Z",
            "run-1",
            "adopt",
            '["task", "x"]',
            "task0001",
            "adopt it",
            "chat",
            "",
            "robin",
        ]
    )
    row2 = "\t".join(
        [
            "2027-01-04T10:13:00Z",
            "run-1",
            "decided",
            "Owner/Repo#1",
            "done",
            "line one\\nline two\\t\\\\end",
            "relay",
            "coord",
            "robin",
        ]
    )
    (folder / "rulings.tsv").write_text("\n".join([HEADER, row1, row2]) + "\n")
    rows = state.read_rulings(folder)
    assert [r["n"] for r in rows] == [1, 2]
    assert (
        rows[0]["kind"] == "adopt"
        and rows[0]["relayed_by"] == ""
        and rows[0]["by"] == "robin"
    )
    assert (
        rows[1]["quoted"] == "line one\nline two\t\\end"
        and rows[1]["relayed_by"] == "coord"
    )


def test_an_absent_rulings_file_is_an_empty_list(root):
    assert state.read_rulings(root / "teamone-iteration-4") == []


@pytest.mark.parametrize(
    "text",
    [
        "wrong\theader\n",
        HEADER + "\ntoo\tfew\n",
        HEADER
        + "\n"
        + "\t".join(
            ["a", "r", "adopt", "k", "v", "bad \\q escape", "chat", "", "robin"]
        )
        + "\n",
        HEADER
        + "\n"
        + "\t".join(["a", "r", "invented", "k", "v", "q", "chat", "", "robin"])
        + "\n",
        HEADER
        + "\n"
        + "\t".join(["a", "r", "adopt", "k", "v", "q", "dashboard", "", "robin"])
        + "\n",
    ],
)
def test_an_unreadable_rulings_file_is_state_invalid_for_that_iteration(root, text):
    folder = root / "teamone-iteration-4"
    folder.mkdir()
    (folder / "rulings.tsv").write_text(text)
    error = refusal("E-CLK-STATE-INVALID", state.read_rulings, folder)
    assert error.iteration == "teamone-iteration-4"


# ---------------------------------------------------------------- the one file written in a planning run
def planning_run(tmp_path):
    run = tmp_path / "planning-run"
    (run / "plan").mkdir(parents=True)
    (run / "record.md").write_text("Status: incomplete\n")
    (run / "state.json").write_text("{}")
    (run / "plan" / "map.json").write_text("{}")
    return run


def snapshot(folder, skip=()):
    out = {}
    for path in sorted(folder.rglob("*")):
        rel = path.relative_to(folder)
        if path.is_file() and rel.parts[0] not in skip:
            out[str(rel)] = (state.sha256(path), path.stat().st_mtime_ns)
    return out


def test_write_contract_leaves_only_the_contract_and_changes_no_other_planning_file(
    tmp_path,
):
    run = planning_run(tmp_path)
    before = snapshot(run)
    state.write_contract(run, "worker_status: partial\n")
    contract = run / "clickup" / "return-contract.yaml"
    assert contract.read_text() == "worker_status: partial\n"
    assert sorted(p.name for p in (run / "clickup").iterdir()) == [
        "return-contract.yaml"
    ]
    assert (
        snapshot(run, skip=("clickup",)) == before
    )  # nothing else changed, not even a file time
    assert sorted(p.name for p in run.iterdir()) == [
        "clickup",
        "plan",
        "record.md",
        "state.json",
    ]
    state.write_contract(
        run, "worker_status: succeeded\n"
    )  # a later start replaces it whole
    assert contract.read_text() == "worker_status: succeeded\n"
    assert sorted(p.name for p in (run / "clickup").iterdir()) == [
        "return-contract.yaml"
    ]
    assert snapshot(run, skip=("clickup",)) == before


def test_write_contract_replaces_a_stale_temporary_file(tmp_path):
    run = planning_run(tmp_path)
    (run / "clickup").mkdir()
    (run / "clickup" / "return-contract.yaml.tmp").write_text("left by a crash")
    state.write_contract(run, "fresh\n")
    assert sorted(p.name for p in (run / "clickup").iterdir()) == [
        "return-contract.yaml"
    ]


def test_write_contract_never_makes_the_planning_run_folder(tmp_path):
    error = refusal(
        "E-CLK-PLAN-NOT-READY", state.write_contract, tmp_path / "absent-run", "x"
    )
    assert error.exit_code == 4
    assert not (tmp_path / "absent-run").exists()


def test_a_failed_rename_leaves_the_old_contract_and_no_temporary_file(
    tmp_path, monkeypatch
):
    run = planning_run(tmp_path)
    state.write_contract(run, "old\n")

    def broken(src, dst):
        raise OSError("disk full")

    with (
        monkeypatch.context() as patch
    ):  # a narrow patch: the folder guard's own patches stay in force
        patch.setattr(state.os, "replace", broken)
        refusal("E-CLK-PLAN-NOT-READY", state.write_contract, run, "new\n")
    assert (run / "clickup" / "return-contract.yaml").read_text() == "old\n"
    assert sorted(p.name for p in (run / "clickup").iterdir()) == [
        "return-contract.yaml"
    ]


def test_a_clickup_name_that_is_a_file_is_refused_and_replaced_by_nothing(tmp_path):
    run = planning_run(tmp_path)
    (run / "clickup").write_text("not a folder")
    refusal("E-CLK-PLAN-NOT-READY", state.write_contract, run, "x")
    assert (run / "clickup").read_text() == "not a folder"
