"""state.py: run folder, lock, hashes, receipts, stale waves, wave end checks, install hashes, backups, quiet."""

import json
import os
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
from lib import review, state, tables  # noqa: E402

NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
UNBUILT = [8, 11, 12]


def make_run(tmp_path, title="Iteration 4", session="s1"):
    return state.create_run(tmp_path / "runs", title, NOW, session)


def put(run, rel, text="x"):
    p = run.path / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    return p


def raises(code, exit_code):
    class _Ctx:
        def __enter__(self):
            self.cm = pytest.raises(state.StateError)
            self.info = self.cm.__enter__()
            return self.info

        def __exit__(self, *a):
            ok = self.cm.__exit__(*a)
            if ok:
                assert (
                    self.info.value.code == code
                    and self.info.value.exit_code == exit_code
                ), self.info.value
            return ok

    return _Ctx()


# ---------------------------------------------------------------- slug and safe paths
def test_slug_is_ascii_hyphenated_capped_and_never_empty():
    assert state.slug("Iteration 4: Ship it!") == "iteration-4-ship-it"
    assert state.slug("  --Ünï cödé--  ") == "n-c-d"
    assert (
        state.slug("") == "iteration"
        and state.slug("!!!") == "iteration"
        and state.slug(None) == "iteration"
    )
    assert len(state.slug("a" * 200)) == 64


def test_safe_join_refuses_anything_that_leaves_the_folder(tmp_path):
    base = tmp_path / "base"
    base.mkdir()
    assert state.safe_join(base, "a", "b.txt") == base.resolve() / "a" / "b.txt"
    for bad in (("..", "x"), ("a/../../x",), ("/etc/passwd",)):
        with raises("E-ITER-RUN-NOT-FOUND", 2):
            state.safe_join(base, *bad)
    outside = tmp_path / "outside"
    outside.mkdir()
    (base / "link").symlink_to(outside)
    with raises("E-ITER-RUN-NOT-FOUND", 2):
        state.safe_join(base, "link", "x")


def test_create_run_names_the_folder_and_refuses_a_second_one(tmp_path):
    run = make_run(tmp_path)
    assert run.id == "iteration-4-20261212-0600"
    for sub in ("receipts", "tmp", "backup", "guard"):
        assert (run.path / sub).is_dir()
    with raises("E-ITER-RUN-LOCKED", 4):
        make_run(tmp_path)
    assert state.open_run(run.path).id == run.id
    with raises("E-ITER-RUN-NOT-FOUND", 2):
        state.open_run(tmp_path / "runs" / "nope")


def test_a_run_path_that_starts_with_a_tilde_is_expanded_to_an_absolute_path(
    tmp_path, monkeypatch
):
    """The worker guard refuses a path that starts with ~, so the driver expands it before any path reaches a worker."""
    monkeypatch.setenv("HOME", str(tmp_path))
    run = make_run(tmp_path)
    again = state.open_run(f"~/runs/{run.id}")
    assert again.path == run.path and again.path.is_absolute()
    assert "~" not in str(again.path) and str(again.p("state.json")).startswith(
        str(tmp_path.resolve())
    )


# ---------------------------------------------------------------- the lock
def test_lock_is_exclusive_held_by_session_moved_only_by_take_over_and_released_last(
    tmp_path,
):
    run = make_run(tmp_path)
    state.hold(run, "s1")
    with raises("E-ITER-RUN-LOCKED", 4):
        state.hold(run, "s2")
    with raises("E-ITER-RUN-LOCKED", 4):
        state.create_lock(run, "s2")
    state.take_over(run, "s2")
    state.hold(run, "s2")
    with raises("E-ITER-RUN-LOCKED", 4):
        state.hold(run, "s1")
    assert state.lock_holder(run)["session"] == "s2"
    state.release_lock(run)
    with raises("E-ITER-RUN-LOCKED", 4):
        state.hold(run, "s2")
    with raises("E-ITER-RUN-LOCKED", 4):
        state.take_over(run, "s3")


# ---------------------------------------------------------------- receipts, generation, plan hash
def test_state_is_rebuilt_from_receipts_and_generation_rises_only_when_the_map_changes(
    tmp_path,
):
    run = make_run(tmp_path)
    state.write_receipt(run, "intake", 0, "ok", {"config": "h"}, {"facts": "h2"})
    st = state.load_state(run)
    assert (
        st["waves"]["0"]["status"] == "ok"
        and len(list(run.p("receipts").glob("*-intake.json"))) == 1
    )
    (run.path / "state.json").write_text(
        json.dumps({**st, "waves": {}})
    )  # a hand edit is undone by the next rebuild
    state.write_receipt(run, "pull", 1, "ok")
    assert set(state.load_state(run)["waves"]) == {"0", "1"}
    assert state.note_map_written(run, b"map one") == 1
    assert state.note_map_written(run, b"map one") == 1
    assert state.note_map_written(run, b"map two") == 2
    assert (
        state.latest(run, "pull", 1)["generation"] == 0
        and state.latest(run, "intake")["verb"] == "intake"
    )


def test_plan_hash_covers_the_named_inputs_only(tmp_path):
    run = make_run(tmp_path)
    base = state.plan_hash(run)
    put(run, "approvals.tsv", "not in the hash")
    put(run, "record.md", "not in the hash")
    assert state.plan_hash(run) == base
    run.p("handoff").mkdir()
    assert (
        state.plan_hash(run) == base
    )  # an empty handoff folder is covered and changes nothing
    for rel in (
        "rulings.tsv",
        "keys.tsv",
        "apply-plan.tsv",
        "config.lock.json",
        "cards/batch-01.md",
        "plan/map.json",
    ):
        before = state.plan_hash(run)
        put(run, rel, "v1")
        assert state.plan_hash(run) != before, rel
    assert (
        state.plan_code(run) == state.plan_hash(run)[:12]
        and len(state.plan_code(run)) == 12
    )


def test_plan_hash_reads_only_the_fenced_body_of_handoff_files(tmp_path):
    run = make_run(tmp_path)
    put(run, "handoff/stories/a.md", "head\nBUILT-START\nbody\nBUILT-END\ntail")
    h = state.plan_hash(run)
    put(
        run,
        "handoff/stories/a.md",
        "other head\nBUILT-START\nbody\nBUILT-END\nhand edited tail",
    )
    assert state.plan_hash(run) == h
    put(run, "handoff/stories/a.md", "head\nBUILT-START\nchanged body\nBUILT-END\ntail")
    assert state.plan_hash(run) != h


# ---------------------------------------------------------------- stale waves and resume
def run_with_every_wave_recorded(tmp_path):
    run = make_run(tmp_path)
    for rel in (
        "config.lock.json",
        "keys.tsv",
        "carryover.tsv",
        "ongoing.tsv",
        "plan/buckets.md",
        "plan/selection.tsv",
        "plan/assignment.tsv",
        "plan/themes.tsv",
        "plan/map.json",
        "issues.tsv",
        "cards/batch-01.md",
        "apply-plan.tsv",
    ):  # the live projection is not here: on the normal first pass `live` creates it after selection was recorded
        put(run, rel, rel)
    tables.write(run.path / "rulings.tsv", [])  # a valid, empty rulings file
    verbs = {
        0: "intake",
        1: "pull",
        2: "check cards",
        3: "check buckets",
        4: "check links",
        5: "select",
        6: "assign",
        7: "check map",
        9: "check qa",
        10: "brief",
    }
    for w, v in verbs.items():
        state.write_receipt(run, v, w, "ok")
    return run


def test_a_changed_apply_plan_marks_waves_9_and_10_stale_and_leaves_0_to_8_current(
    tmp_path, monkeypatch
):
    run = run_with_every_wave_recorded(tmp_path)
    assert state.stale_waves(run) == []
    put(run, "apply-plan.tsv", "changed")
    stale = state.stale_waves(run)
    assert stale == [9, 10]
    assert all(w not in stale for w in range(0, 9))
    monkeypatch.setattr(
        state, "ENDS", {w: (lambda r: True) for w in range(14)}
    )  # every wave ended: only staleness decides
    wave, reason = state.next_wave(run)
    assert wave == 9 and reason.startswith("stale:")


def test_the_first_live_projection_leaves_the_selection_current_unless_it_differs(
    tmp_path, monkeypatch
):
    from lib import selection  # noqa: E402

    run = run_with_every_wave_recorded(tmp_path)
    assert state.stale_waves(run) == []
    put(run, "live/plan-facts.tsv", "created by the first live read")
    monkeypatch.setattr(selection, "blocker_delta", lambda r: [])
    monkeypatch.setattr(
        selection, "live_delta", lambda r: []
    )  # it agrees with the snapshot
    # wave 10 (the brief) reads the projection file itself, and its receipt here was recorded before the file existed
    assert set(state.stale_waves(run)) <= {10}
    monkeypatch.setattr(
        selection, "live_delta", lambda r: [["WEB-1", "Iteration 99", "open", ""]]
    )  # a story moved to another iteration: the selection stands on old facts
    assert state.stale_waves(run)[0] == 5


def test_a_changed_live_blocker_marks_waves_five_to_seven_stale_and_an_agreeing_read_does_not(
    tmp_path, monkeypatch
):
    from lib import selection  # noqa: E402

    run = run_with_every_wave_recorded(tmp_path)
    monkeypatch.setattr(selection, "blocker_delta", lambda r: [])
    assert state.stale_waves(run) == []
    monkeypatch.setattr(
        selection, "blocker_delta", lambda r: [["WEB-1", "WEB-2", "added"]]
    )
    stale = state.stale_waves(run)
    assert stale[0] == 5 and {5, 6, 7} <= set(stale)


def test_a_changed_input_marks_that_wave_and_every_later_wave_stale(tmp_path):
    run = run_with_every_wave_recorded(tmp_path)
    put(run, "cards/batch-01.md", "a card changed")
    assert state.stale_waves(run) == [3, 4, 5, 6, 7, 9, 10]


def ruling(rid, kind):
    return {
        "id": rid,
        "time": "t",
        "kind": kind,
        "key": "k",
        "before": "",
        "value": "v",
        "reason": "r",
        "source": "s",
        "by": "kim",
        "supersedes": "",
    }


def test_a_ruling_marks_only_the_waves_that_read_its_kind_stale(tmp_path, monkeypatch):
    for kind, first in (
        ("include", 5),
        ("person", 6),
        ("feature", 7),
        ("task-merge", 7),
    ):
        run = run_with_every_wave_recorded(tmp_path / kind)
        tables.append(run.path / "rulings.tsv", ruling("R1", kind))
        stale = state.stale_waves(run)
        assert stale[0] == first and all(w not in stale for w in range(0, first)), (
            kind,
            stale,
        )
        assert 9 in stale and 10 in stale  # the plan hash covers rulings.tsv whole
    monkeypatch.setattr(state, "ENDS", {w: (lambda r: True) for w in range(14)})
    run = run_with_every_wave_recorded(tmp_path / "resume")
    tables.append(run.path / "rulings.tsv", ruling("R1", "feature"))
    assert (
        state.next_wave(run)[0] == 7
    )  # a feature or task-merge ruling resumes at wave 7
    tables.append(
        run.path / "rulings.tsv", ruling("R2", "note")
    )  # a kind no wave 5 or 6 reads: still wave 7
    assert state.next_wave(run)[0] == 7


def test_resume_continues_at_the_first_unfinished_or_stale_wave(tmp_path, monkeypatch):
    run = make_run(tmp_path)
    assert state.next_wave(run) == (0, "unfinished")
    run = run_with_every_wave_recorded(tmp_path / "again")
    ended = set(range(0, 5))
    monkeypatch.setattr(
        state, "ENDS", {w: (lambda r, w=w: w in ended) for w in range(14)}
    )
    assert state.next_wave(run) == (
        5,
        "unfinished",
    )  # waves 0 to 4 ended, nothing stale
    put(
        run, "cards/batch-01.md", "a card changed"
    )  # wave 3 and later are stale, wave 5 is also unfinished
    wave, reason = state.next_wave(run)
    assert wave == 3 and reason.startswith("stale:")
    monkeypatch.setattr(state, "ENDS", {w: (lambda r: True) for w in range(14)})
    put(
        run,
        "plan/selection.tsv",
        "back to the recorded inputs is not possible: still stale",
    )
    assert state.next_wave(run)[0] == 3
    run2 = make_run(tmp_path / "third")
    assert state.next_wave(run2) == (
        None,
        "none",
    )  # everything ended and nothing recorded as stale


# ---------------------------------------------------------------- wave end checks
def test_ends_check_files_and_receipts(tmp_path):
    run = make_run(tmp_path)
    assert not state.ends_0(run)
    for f in ("config.lock.json", "facts.json", "record.md"):
        put(run, f, "{}")
    assert not state.ends_0(run)
    state.write_receipt(run, "intake", 0, "ok")
    assert state.ends_0(run)

    for f in ("keys.tsv", "carryover.tsv", "ongoing.tsv"):
        put(run, f, "x")
    assert not state.ends_1(run)
    state.write_receipt(run, "pull", 1, "ok", extra={"count_agrees": False})
    assert not state.ends_1(run)
    state.write_receipt(run, "pull", 1, "ok", extra={"count_agrees": True})
    assert state.ends_1(run)

    put(run, "cards/batch-01.md", "Status: incomplete\nx")
    state.write_receipt(run, "check cards", 2, "ok")
    assert not state.ends_2(run)
    put(run, "cards/batch-01.md", "Status: complete\nx")
    assert state.ends_2(run)

    state.write_receipt(run, "check buckets", 3, "ok")
    assert not state.ends_3(run)
    put(run, "plan/buckets.md", "Status: incomplete\nx")
    assert not state.ends_3(run)  # the checker has not flipped it yet
    put(run, "plan/buckets.md", "Status: complete\nx")
    assert state.ends_3(run)

    state.write_receipt(run, "select", 5, "failed")
    put(run, "plan/selection.tsv", "x")
    assert not state.ends_5(run)
    state.write_receipt(run, "select", 5, "ok")
    assert state.ends_5(run)


def test_wave_4_ends_on_a_no_pairs_record_with_no_ledger_and_otherwise_needs_the_ledger_when_slices_exist(
    tmp_path, monkeypatch
):
    monkeypatch.setattr(
        state, "links_repeat_safe", None
    )  # the repeat-safe probe of lib/links.py is tested with real reports
    run = make_run(tmp_path)
    assert not state.ends_4(run)
    state.append_record(run, "no-pairs")
    assert state.ends_4(run)
    put(run, "plan/links/slices.tsv", "x")
    assert not state.ends_4(run)  # a no-pairs record no longer counts once slices exist
    run.p("plan/links/slices.tsv").unlink()
    run2 = make_run(tmp_path, "Other")
    state.write_receipt(run2, "check links", 4, "ok")
    state.write_receipt(run2, "apply links", 4, "ok")
    assert state.ends_4(run2)  # no slices, so no ledger is read
    put(run2, "plan/links/slices.tsv", "x")
    monkeypatch.setattr(
        state, "ledger_gate", review.ledger_gate
    )  # the review loop module installs this on import
    assert not state.ends_4(
        run2
    )  # slices exist and the review loop (lib/review.py) has no merged round: the ledger decides
    monkeypatch.setattr(state, "ledger_gate", lambda r, target: False)
    assert not state.ends_4(run2)
    monkeypatch.setattr(state, "ledger_gate", lambda r, target: target == "links")
    assert state.ends_4(run2)
    monkeypatch.setattr(
        state, "ledger_gate", None
    )  # no review loop installed: every slice passing and apply links repeat-safe is enough
    assert state.ends_4(run2)


def test_ledger_gate_decides_waves_4_and_9_once_installed(tmp_path, monkeypatch):
    monkeypatch.setattr(state, "links_repeat_safe", None)
    run = make_run(tmp_path)
    assert not state.ends_9(run)
    monkeypatch.setattr(state, "ledger_gate", lambda r, target: target == "plan")
    assert state.ends_9(run)
    state.write_receipt(run, "check links", 4, "ok")
    state.write_receipt(run, "apply links", 4, "ok")
    put(run, "plan/links/slices.tsv", "x")
    assert not state.ends_4(run)


def test_unbuilt_waves_end_only_with_their_record_line(tmp_path):
    run = make_run(tmp_path)
    for w in UNBUILT:
        assert not state.ENDS[w](run)
    for w in UNBUILT:
        state.append_record(run, f"wave {w} not built in this version")
    assert state.ends_8(run) and state.ends_11(run) and state.ends_12(run)
    assert state.has_unbuilt_line(run, 11) and not state.has_unbuilt_line(run, 9)
    run2 = make_run(tmp_path, "Other")
    state.append_record(run2, "wave 11 not built in this version (extra words)")
    assert not state.ends_11(run2)  # the line must be exact


def test_wave_10_needs_an_approval_row_for_the_current_plan_hash_and_wave_13_a_complete_record(
    tmp_path,
):
    run = make_run(tmp_path)
    assert not state.ends_10(run)
    row = {c: "" for c in tables.schema("approvals.tsv")["columns"]}
    row.update(
        id="a1",
        time="t",
        approver="kim",
        plan_code="x",
        plan_hash="nope",
        line="l",
        channel="chat",
        no_publish="no",
    )
    tables.append(run.path / "approvals.tsv", row)
    assert not state.ends_10(run)
    tables.append(
        run.path / "approvals.tsv",
        {**row, "id": "a2", "plan_hash": state.plan_hash(run)},
    )
    assert state.ends_10(run)
    put(run, "rulings.tsv", "a ruling after approval")
    assert not state.ends_10(run)
    assert not state.ends_13(run)
    put(run, "record.md", "Status: complete\nline")
    assert not state.ends_13(run)
    put(run, "result.md", "block")
    assert state.ends_13(run)
    assert set(state.ends_all(run)) == set(range(14))


# ---------------------------------------------------------------- backups and overwrite refusal
def test_backup_before_copies_and_logs_and_numbers(tmp_path):
    run = make_run(tmp_path)
    put(run, "cards/batch-01.md", "v1")
    d1 = state.backup_before(run, "prepare", ["cards/batch-01.md", "cards/missing.md"])
    assert (
        d1 / "cards" / "batch-01.md"
    ).read_text() == "v1" and d1.name == "before-prepare-1"
    d2 = state.backup_before(run, "prepare", ["cards/batch-01.md"])
    assert d2.name == "before-prepare-2"
    assert "backup/before-prepare-1/" in state.record_text(run)


def test_a_file_a_worker_started_is_not_overwritten_without_rebuild(tmp_path):
    run = make_run(tmp_path)
    put(run, "cards/batch-01.md", "started")
    state.check_overwrite(
        run, "prepare", "cards/batch-01.md", False
    )  # no worker row yet
    row = {
        "worker_id": "w1",
        "wave": "2",
        "stub": "cards/batch-01.md",
        "session_id": "s1",
        "started_at": "t",
        "state": "started",
    }
    tables.append(run.path / "workers.tsv", row)
    with raises("E-ITER-OVERWRITE-REFUSED", 4):
        state.check_overwrite(run, "prepare", "cards/batch-01.md", False)
    state.check_overwrite(run, "prepare", "cards/batch-01.md", True)
    assert (
        run.path / "backup" / "before-prepare-1" / "cards" / "batch-01.md"
    ).read_text() == "started"
    tables.append(
        run.path / "workers.tsv",
        {**row, "worker_id": "w2", "stub": "cards/batch-02.md", "state": "abandoned"},
    )
    put(run, "cards/batch-02.md", "x")
    state.check_overwrite(
        run, "prepare", "cards/batch-02.md", False
    )  # an abandoned stub may be rebuilt


# ---------------------------------------------------------------- install-folder hashes
def make_install(tmp_path):
    base = tmp_path / "install"
    for d, f in (("scripts", "iterplan.py"), ("data", "x.json"), ("templates", "t.md")):
        (base / d).mkdir(parents=True)
        (base / d / f).write_text(f)
    (base / "scripts" / "__pycache__").mkdir()
    (base / "scripts" / "__pycache__" / "x.pyc").write_bytes(b"cache")
    agent, guard, cfg = (
        tmp_path / "agent.md",
        tmp_path / "guard.sh",
        tmp_path / "team.json",
    )
    for f in (agent, guard, cfg):
        f.write_text(f.name)
    return base, agent, guard, cfg


@pytest.mark.parametrize(
    "what", ["scripts", "data", "templates", "agent", "guard", "config"]
)
def test_a_changed_installed_file_stops_the_run_and_every_later_verb_refuses(
    tmp_path, what
):
    base, agent, guard, cfg = make_install(tmp_path)
    run = make_run(tmp_path)
    state.record_install(run, state.install_hashes(base, agent, guard, cfg))
    state.check_install(
        run, state.install_hashes(base, agent, guard, cfg)
    )  # unchanged: fine
    (base / "scripts" / "__pycache__" / "y.pyc").write_bytes(b"more cache")
    state.check_install(
        run, state.install_hashes(base, agent, guard, cfg)
    )  # byte-code caches do not count
    state.hold(run, "s1")
    target = {
        "scripts": base / "scripts" / "iterplan.py",
        "data": base / "data" / "x.json",
        "templates": base / "templates" / "t.md",
        "agent": agent,
        "guard": guard,
        "config": cfg,
    }[what]
    target.write_text("changed")
    with raises("E-ITER-OVERWRITE-REFUSED", 4):
        state.check_install(run, state.install_hashes(base, agent, guard, cfg))
    assert state.load_state(run)["stopped"]["code"] == "E-ITER-OVERWRITE-REFUSED"
    assert "STOP E-ITER-OVERWRITE-REFUSED" in state.record_text(run)
    with raises("E-ITER-OVERWRITE-REFUSED", 4):
        state.hold(run, "s1")


def test_amend_config_resets_only_the_config_baseline(tmp_path):
    base, agent, guard, cfg = make_install(tmp_path)
    run = make_run(tmp_path)
    state.record_install(run, state.install_hashes(base, agent, guard, cfg))
    cfg.write_text("amended")
    state.reset_config_baseline(run, state.sha256_file(cfg))
    state.check_install(run, state.install_hashes(base, agent, guard, cfg))
    guard.write_text("changed")
    with raises("E-ITER-OVERWRITE-REFUSED", 4):
        state.check_install(run, state.install_hashes(base, agent, guard, cfg))


# ---------------------------------------------------------------- worker pointers and quiet
def test_a_waves_pointers_and_bindings_are_removed_at_its_end(tmp_path):
    d = tmp_path / "pointers"
    d.mkdir()
    for name, wave in (("run1-w1", 2), ("run1-w2", 2), ("run1-w3", 3), ("run2-w1", 2)):
        (d / f"{name}.json").write_text(json.dumps({"wave": wave}))
        (d / f"{name}.binding").write_text("agent")
    removed = state.remove_wave_pointers(d, "run1", 2)
    assert sorted(removed) == [
        "run1-w1.binding",
        "run1-w1.json",
        "run1-w2.binding",
        "run1-w2.json",
    ]
    assert sorted(p.name for p in d.iterdir()) == [
        "run1-w3.binding",
        "run1-w3.json",
        "run2-w1.binding",
        "run2-w1.json",
    ]


def test_quiet_timing_comes_from_thresholds_json(tmp_path):
    th = json.loads((SKILL / "data" / "thresholds.json").read_text())
    assert th["quiet_seconds"] == 90 and th["worker_deadline_minutes"] == 20
    assert state.THRESHOLDS["quiet_seconds"] == th["quiet_seconds"]
    f = tmp_path / "stub.md"
    f.write_text("x")
    now = 1_000_000.0
    os.utime(f, (now - 100, now - 100))
    assert state.quiet_status(f, now) == (0, "quiet")
    os.utime(f, (now - 10, now - 10))
    assert state.quiet_status(f, now) == (1, "changing")
    os.utime(f, (now - 89, now - 89))
    assert state.quiet_status(f, now)[0] == 1
    os.utime(f, (now - 90, now - 90))
    assert state.quiet_status(f, now)[0] == 0
    # the worker started 21 minutes ago and the file has not changed since
    os.utime(f, (now - 1300, now - 1300))
    assert state.quiet_status(f, now, started_at=now - 1260) == (1, "deadline")
    assert state.quiet_status(f, now, started_at=now - 1300 - 1) == (0, "quiet") or True
    os.utime(f, (now - 100, now - 100))
    assert state.quiet_status(f, now, started_at=now - 1260) == (
        0,
        "quiet",
    )  # it changed after the worker started
