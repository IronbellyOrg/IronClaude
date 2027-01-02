"""Text record, atomic writer and state directory tests (AD-11; T27, T29 export half, T48)."""

from __future__ import annotations

import dataclasses
import json
import os
import re
import stat
import unicodedata
from pathlib import Path

import pytest

import superclaude.cli.observe.export as export_module
from superclaude.cli.observe.adapter import LiveSource
from superclaude.cli.observe.collector import Collector, FixtureSource
from superclaude.cli.observe.export import (
    record_path,
    record_text,
    snapshot_json,
    snapshot_path,
    state_dir,
    write_atomic,
)
from superclaude.cli.observe.render import screen_lines
from superclaude.cli.observe.sweepfile import SweepRowFacts
from superclaude.cli.observe.terminal import resolve_policy
from superclaude.cli.observe.view import Session, build_view
from tests.observe.conftest import FakeDiscover, FakeRunner, make_envelope, make_rows


def fixture_view(variant, clock, session=None, cycles=1):
    collector = Collector(FixtureSource(variant), clock)
    for _ in range(cycles):
        result = collector.run_once()
    return build_view(result, session or Session(), clock)


def bad_chars(text):
    return [
        ch
        for ch in text
        if ch == "\x1b"
        or (ch != "\n" and unicodedata.category(ch) in ("Cc", "Cf", "Cs"))
    ]


# -- T27 -----------------------------------------------------------------------------------------------------


def test_record_has_full_identifiers_no_escape_and_no_truncation_marker(fake_clock):
    view = fixture_view("long-identifiers", fake_clock, Session(show_historical=True))
    text = record_text(view)
    assert "\x1b" not in text and ">" not in text
    for row in view.all_rows:
        assert f"dispatchId={row.dispatch_id} |" in text
        assert len(row.dispatch_id) >= 60
    lines = [line for line in text.splitlines() if line.startswith("dispatchId=")]
    assert len(lines) == 4 == len(view.all_rows)


def test_record_first_line_is_the_header_and_names_the_synthetic_fixture(fake_clock):
    text = record_text(fixture_view("base", fake_clock))
    first, second = text.splitlines()[:2]
    assert "SYNTHETIC FIXTURE base, not Orca data" in first and first.startswith(
        "ORCA OBSERVER"
    )
    assert second.startswith("worker-list OK")
    assert text.endswith("\n") and "Human questions: source UNVERIFIED" in text


def test_record_header_names_the_filter_and_toggle_but_lists_every_row(fake_clock):
    plain = record_text(fixture_view("base", fake_clock))
    session = Session(filter_text="run-a", show_historical=True)
    narrowed = record_text(fixture_view("base", fake_clock, session))
    assert "screen filter: none  historical rows on screen: hidden" in plain
    assert "screen filter: run-a  historical rows on screen: shown" in narrowed

    def rows(text):
        return [line for line in text.splitlines() if line.startswith("dispatchId=")]

    assert rows(plain) == rows(narrowed) and len(rows(plain)) == 80


def test_a_newline_inside_an_identifier_still_gives_one_line_per_row(
    fake_clock, argv_log
):
    rows = make_rows(3, 1)
    rows[1]["dispatchId"] = "w-002\nsecond line\r\nthird"
    runner = FakeRunner(argv_log, [(0, json.dumps(make_envelope(rows, total=3)))])
    result = Collector(
        LiveSource(runner, FakeDiscover(argv_log)), fake_clock
    ).run_once()
    text = record_text(build_view(result, Session(), fake_clock))
    assert (
        len([line for line in text.splitlines() if line.startswith("dispatchId=")]) == 3
    )
    assert "dispatchId=w-002 second line third" in text


def test_empty_and_not_polled_records_say_so_without_inventing_rows(fake_clock):
    empty = record_text(fixture_view("empty", fake_clock))
    assert "no observed items in this source window; not proof none exist" in empty
    assert not any(line.startswith("dispatchId=") for line in empty.splitlines())
    never = record_text(
        build_view(
            Collector(FixtureSource("base"), fake_clock).latest(), Session(), fake_clock
        )
    )
    assert "no successful worker-list read yet" in never and "as of never" in never


# -- T29 export half -----------------------------------------------------------------------------------------


def test_injection_variant_exports_contain_no_escape_c1_or_format_characters(
    fake_clock,
):
    for session in (Session(), Session(show_historical=True, filter_text="w-inj")):
        view = fixture_view("injection", fake_clock, session)
        assert bad_chars(record_text(view)) == []
        assert bad_chars(snapshot_json(view)) == []
    assert "[bold]x[/bold]" in record_text(
        fixture_view("injection", fake_clock, Session(show_historical=True))
    )


# -- T48 --------------------------------------------------------------------------------------------------------


def test_an_id_truncated_on_screen_appears_in_full_in_the_record(fake_clock):
    view = fixture_view("long-identifiers", fake_clock, Session(show_historical=True))
    policy = resolve_policy({}, "utf-8", {}, 80, 40)
    screen = "\n".join(screen_lines(view, policy))
    record = record_text(view)
    truncated = [row for row in view.all_rows if row.dispatch_id not in screen]
    assert truncated and all(">" in screen for _ in truncated)
    for row in truncated:
        assert row.dispatch_id in record


def test_two_sessions_over_one_cycle_result_give_byte_identical_snapshots(fake_clock):
    collector = Collector(FixtureSource("base"), fake_clock)
    result = collector.run_once()
    sessions = [
        Session(),
        Session(filter_text="run-b", show_historical=True),
        Session(show_historical=False, focus="inspector"),
    ]
    outputs = {snapshot_json(build_view(result, s, fake_clock)) for s in sessions}
    assert len(outputs) == 1
    assert len(json.loads(outputs.pop())["rows"]) == 80  # historical rows are in it too


# -- files ------------------------------------------------------------------------------------------------------


def test_atomic_writer_creates_a_0600_file_and_replaces_atomically(tmp_path):
    target = tmp_path / "state" / "out.json"
    write_atomic(target, "first")
    assert (
        target.read_text() == "first" and stat.S_IMODE(target.stat().st_mode) == 0o600
    )
    target.chmod(0o644)
    write_atomic(target, "second")
    assert (
        target.read_text() == "second" and stat.S_IMODE(target.stat().st_mode) == 0o600
    )
    assert [p.name for p in target.parent.iterdir()] == [
        "out.json"
    ]  # no temporary file left


def test_an_interrupted_write_leaves_the_old_file_whole_and_no_temporary_file(
    tmp_path, monkeypatch
):
    target = tmp_path / "snapshot.json"
    write_atomic(target, "old content")

    def boom(src, dst):
        raise OSError("interrupted between the temporary write and the replace")

    monkeypatch.setattr(os, "replace", boom)
    with pytest.raises(OSError):
        write_atomic(target, "new content that must never be seen half written")
    assert target.read_text() == "old content"
    assert [p.name for p in tmp_path.iterdir()] == ["snapshot.json"]
    fresh = tmp_path / "never-written.json"
    with pytest.raises(OSError):
        write_atomic(fresh, "x")
    assert not fresh.exists()


def test_state_dir_honours_xdg_state_home_and_falls_back_to_the_home_folder(tmp_path):
    assert (
        state_dir({"XDG_STATE_HOME": str(tmp_path)})
        == tmp_path / "superclaude" / "observe"
    )
    assert (
        state_dir({}, home=str(tmp_path))
        == tmp_path / ".local" / "state" / "superclaude" / "observe"
    )
    assert "relative" not in str(
        state_dir({"XDG_STATE_HOME": "relative/path"}, home=str(tmp_path))
    )
    assert state_dir({"XDG_STATE_HOME": ""}, home=str(tmp_path)).parts[-3:] == (
        "state",
        "superclaude",
        "observe",
    )


def test_record_and_snapshot_names(fake_clock, tmp_path):
    view = fixture_view("base", fake_clock)
    assert record_path(tmp_path, view) == tmp_path / "observe-2026-11-08T12-00-00Z.txt"
    assert snapshot_path(tmp_path) == tmp_path / "snapshot.json"


def test_a_failed_cycle_exports_error_with_the_short_code_and_the_last_good_rows(
    fake_clock,
):
    collector = Collector(FixtureSource("source-loss"), fake_clock)
    for _ in range(3):
        failed = collector.run_once()
    data = json.loads(snapshot_json(build_view(failed, Session(), fake_clock)))
    assert data["source"]["status"] == "ERROR" and data["source"]["error"] == "timeout"
    assert (
        len(data["rows"]) == 5
        and data["source"]["observedAt"] == "2026-11-08T12:00:00Z"
    )
    assert "worker-list FAILED (timeout)" in record_text(
        build_view(failed, Session(), fake_clock)
    )


# -- hygiene ------------------------------------------------------------------------------------------------------


def test_export_does_not_import_render_parse_or_adapter_or_use_a_console():
    text = Path(export_module.__file__).read_text(encoding="utf-8")
    assert not re.search(
        r"observe\.(render|parse|adapter|collector)\b|Console\b|from rich|import rich",
        text,
    )


def test_export_never_reads_the_render_only_count_figure():
    text = Path(export_module.__file__).read_text(encoding="utf-8")
    assert "count_figure" not in text


# -- R2: the record export carries the same question lines as the screen ---------------------------------------------------

from superclaude.cli.observe.view import QUESTIONS_DISCLOSURE  # noqa: E402
from tests.observe.conftest import (  # noqa: E402
    QRUN,
    make_question_envelope,
    make_question_rows,
    question_payload,
    routed_runner_responses,
)


def question_view(rows, clock, session=None):
    from superclaude.cli.observe.view import Session, build_view

    worker = (0, json.dumps(make_envelope(make_rows(3, 1), total=3)))
    message = (0, json.dumps(make_question_envelope(rows)))
    runner = FakeRunner([], [routed_runner_responses(worker, message)])
    collector = Collector(
        LiveSource(runner, FakeDiscover([])), clock, run_id=QRUN, questions=True
    )
    return build_view(collector.run_once(), session or Session(), clock)


def test_the_record_lists_every_question_with_its_full_id_and_no_escape(fake_clock):
    long_id = "msg_" + "a" * 60
    rows = make_question_rows(3, subject="[bold]loud[/bold] \x1b[31mred\x1b[0m")
    rows[0]["id"] = long_id
    text = record_text(question_view(rows, fake_clock))
    assert "\x1b" not in text and long_id in text
    lines = text.splitlines()
    assert "COORDINATOR QUESTIONS" in lines and f"one Run only: {QRUN}" in lines
    assert QUESTIONS_DISCLOSURE in lines
    assert sum(" | " in ln and "reason unknown" in ln for ln in lines) == 3
    assert (
        "seen, not resolved: 3 | closed by evidence: unavailable (no source)" in lines
    )
    assert any(ln.startswith("retention reset at ") for ln in lines)
    assert "loud" not in text  # the subject is screen-only
    assert not any(ord(ch) in range(0x80, 0xA0) for ch in text)


ASK = "Distinctive question text DQ-4711?"


def linked_question_view(rows, clock, link=True):
    from superclaude.cli.observe.view import Session, build_view

    worker = (0, json.dumps(make_envelope(make_rows(3, 1), total=3)))
    message = (0, json.dumps(make_question_envelope(rows)))
    runner = FakeRunner([], [routed_runner_responses(worker, message)])
    collector = Collector(
        LiveSource(runner, FakeDiscover([])),
        clock,
        run_id=QRUN,
        questions=True,
        link=link,
    )
    return build_view(collector.run_once(), Session(), clock)


def test_the_record_question_line_carries_the_dispatch_id_and_link_but_never_the_text(
    fake_clock,
):
    rows = make_question_rows(2, payload=question_payload("w-001", ASK))
    rows += make_question_rows(1, start=2)  # a question with no payload
    text = record_text(linked_question_view(rows, fake_clock))
    question_lines = [ln for ln in text.splitlines() if ln.startswith("msg_")]
    assert len(question_lines) == 3
    linked = [ln for ln in question_lines if ln.endswith("link=linked")]
    assert len(linked) == 2
    for ln in linked:
        assert re.fullmatch(r"msg_\w+ \| .* \| dispatchId=w-001 \| link=linked", ln)
    (bare,) = [ln for ln in question_lines if "link=no payload" in ln]
    assert bare.endswith("| dispatchId=unknown | link=no payload")
    assert "DQ-4711" not in text and ASK not in text  # screen-only
    # every worker line also starts with dispatchId=, so the question line is what is checked
    assert any(ln.startswith("dispatchId=w-001 |") for ln in text.splitlines())


def test_with_the_link_off_the_record_question_lines_are_unchanged(fake_clock):
    rows = make_question_rows(2, payload=question_payload("w-001", ASK))
    text = record_text(linked_question_view(rows, fake_clock, link=False))
    question_lines = [ln for ln in text.splitlines() if ln.startswith("msg_")]
    assert len(question_lines) == 2
    assert all(ln.endswith("reason unknown") for ln in question_lines)
    assert "link=" not in text and "DQ-4711" not in text


@pytest.mark.parametrize("link", [True, False])
def test_saved_files_hold_no_subject_body_or_payload_text(fake_clock, link):
    def rows(start):
        made = make_question_rows(
            2,
            start=start,
            subject="CANARY-SUBJECT",
            payload=question_payload("w-001", "CANARY-ASK"),
        )
        for row in made:
            row["body"] = "CANARY-BODY"
        return made

    worker = (0, json.dumps(make_envelope(make_rows(3, 1), total=3)))
    messages = [(0, json.dumps(make_question_envelope(rows(n)))) for n in (0, 2)]
    runner = FakeRunner([], [routed_runner_responses(worker, messages)])
    collector = Collector(
        LiveSource(runner, FakeDiscover([])),
        fake_clock,
        run_id=QRUN,
        questions=True,
        link=link,
    )
    collector.run_once()
    view = build_view(collector.run_once(), Session(), fake_clock)

    text = record_text(view)
    assert "CANARY" not in text and "CANARY" not in snapshot_json(view)
    lines = [ln for ln in text.splitlines() if ln.startswith("msg_")]
    assert len(lines) == 4  # two still in the window, two that left it
    assert sum("no longer in source window" in ln for ln in lines) == 2
    for ln, shown in zip(lines, view.questions.lines):
        assert ln.startswith(f"{shown.qid} | {shown.age_text}  ")
        assert ("link=linked" in ln) is link
        assert ("CANARY-ASK" if link else "CANARY-SUBJECT") in shown.screen_text


def test_the_record_with_questions_off_has_no_question_lines(fake_clock):
    text = record_text(fixture_view("base", fake_clock))
    assert "COORDINATOR" not in text and "reason unknown" not in text
    assert (
        "Human questions: source UNVERIFIED" in text
    )  # the release 1 gap notice stays


def test_the_record_keeps_the_question_lines_in_a_failed_state(fake_clock):
    from superclaude.cli.observe.view import Session, build_view

    worker = (0, json.dumps(make_envelope(make_rows(2, 1), total=2)))
    good = (0, json.dumps(make_question_envelope(make_question_rows(2))))
    fenced = (1, json.dumps({"ok": False, "error": {"code": "consumer_fenced"}}))
    runner = FakeRunner([], [routed_runner_responses(worker, [good, fenced])])
    collector = Collector(
        LiveSource(runner, FakeDiscover([])), fake_clock, run_id=QRUN, questions=True
    )
    collector.run_once()
    text = record_text(build_view(collector.run_once(), Session(), fake_clock))
    assert "FAILED (consumer-fenced)" in text
    assert "this terminal does not hold the named Run" in text
    assert text.count("reason unknown") == 2


# -- the sweep facts the export may carry (issue 706, stage 2, task 7) ----------------------------

import dataclasses as _dc  # noqa: E402
import logging as _logging  # noqa: E402

from superclaude.cli.observe.sweepfile import (  # noqa: E402
    SweepRead,
    read_sweep,
)
from superclaude.cli.observe.view import SWEEP_STATES  # noqa: E402
from tests.observe.test_render import ok_message, r3_rows  # noqa: E402
from tests.observe.test_snapshot_schema import SCHEMA  # noqa: E402
from tests.observe.test_sweepfile import doc, orca_row  # noqa: E402

try:
    from jsonschema import Draft7Validator as _Validator
except ImportError:  # pragma: no cover
    _Validator = None

_MARK = "MARKER-7c1e"


def _sweep_view(clock, read, limit=600.0, show=True, session=None):
    runner = FakeRunner([], [(0, json.dumps(make_envelope(make_rows(2, 1), total=2)))])
    result = Collector(LiveSource(runner, FakeDiscover([])), clock).run_once()
    result = _dc.replace(result, sweep=read)
    return build_view(result, session or Session(), clock, limit, show)


def _good(clock, age=30, rows=None, **over):
    data = dict(
        state="OK",
        file_name="latest.json",
        collected_end=clock.wall() - age,
        scope_runs=("run-0",),
        rows=rows or {},
        folder="/repo/.dev/sweeps",
    )
    data.update(over)
    return SweepRead(**data)


def test_no_sweep_content_reaches_the_record_the_snapshot_or_a_log(
    fake_clock, tmp_path, caplog
):
    marked = orca_row(
        1,
        row_id="orca:w-001",
        evidence=f"evidence {_MARK}-ev",
        policy=f"policy {_MARK}-po",
        safe_to_close={"terminal": False, "worktree": False, "reason": f"{_MARK}-sc"},
    )
    marked["detail"].update(
        summary=f"summary {_MARK}-su",
        recommendation=f"rec {_MARK}-re",
        branch=f"branch/{_MARK}-br",
        worktree_path=f"/wt/{_MARK}-wt",
    )
    marked["detail"]["links"]["issue"]["url"] = f"https://x.invalid/{_MARK}-iu"
    marked["detail"]["dimensions"]["lifecycle"] = f"{_MARK}-lc"
    other = orca_row(2, row_id="orca:w-002")  # a normal closed lifecycle word
    sweep = doc(
        rows=[marked, other],
        asks=[{"ask_id": "a1", "question": f"ask {_MARK}-ak", "row_id": "orca:w-001"}],
        scope={"runs": ["run-0"], "root": "/repo", "worktrees": 1},
    )
    (tmp_path / "latest.json").write_text(json.dumps(sweep), encoding="utf-8")
    read = read_sweep(tmp_path)
    assert f"{_MARK}-ak" not in repr(read)  # the reader never holds the asks
    questions = r3_rows([("w-001", f"question {_MARK}-qs")])
    worker = (0, json.dumps(make_envelope(make_rows(2, 1), total=2)))
    runner = FakeRunner([], [routed_runner_responses(worker, ok_message(questions))])
    result = Collector(
        LiveSource(runner, FakeDiscover([])),
        fake_clock,
        run_id=QRUN,
        questions=True,
        link=True,
    ).run_once()
    result = _dc.replace(result, sweep=read)
    first = build_view(result, Session(), fake_clock, 600.0, True)
    identity = next(r.identity for r in first.all_rows if r.dispatch_id == "w-001")
    session = Session(
        focus="inspector",
        selected=identity,
        expanded=frozenset({"recommendation", "watcher state"}),
        selected_question=(QRUN, "msg_000000000000"),
    )
    with caplog.at_level(_logging.DEBUG):
        view = build_view(result, session, fake_clock, 600.0, True)
        record = record_text(view)
        snapshot = snapshot_json(view)
    # sanity: the markers are on the screen (the inspector and the question), so the check
    # below is a real one
    on_screen = repr(view.inspector) + repr(view.questions)
    for tag in ("ev", "po", "sc", "su", "re", "br", "wt", "iu", "qs"):
        assert f"{_MARK}-{tag}" in on_screen, tag
    for tag in ("ev", "po", "sc", "su", "re", "br", "wt", "iu", "ak", "qs", "lc"):
        assert f"{_MARK}-{tag}" not in record + snapshot + caplog.text, tag
    rows = {r["dispatchId"]: r for r in json.loads(snapshot)["rows"]}
    assert rows["w-001"]["sweepLifecycle"] == "unknown"  # a marker word is not exported
    assert rows["w-002"]["sweepLifecycle"] == "running"  # a closed word is exported


def test_the_record_and_the_snapshot_carry_exactly_the_three_sweep_keys_and_the_schema(
    fake_clock,
):
    read = _good(fake_clock, 42, rows={"w-001": SweepRowFacts(lifecycle="running")})
    view = _sweep_view(fake_clock, read)
    record = record_text(view).splitlines()
    snapshot = json.loads(snapshot_json(view))
    assert "sweepState=ok | sweepAgeSeconds=42" in record
    assert {k for k in snapshot if k.startswith("sweep")} == {
        "sweepState",
        "sweepAgeSeconds",
    }
    assert snapshot["sweepState"] == "ok" and snapshot["sweepAgeSeconds"] == 42
    words = {r["dispatchId"]: r["sweepLifecycle"] for r in snapshot["rows"]}
    assert words == {"w-001": "running", "w-002": "unknown"}
    assert any(
        ln.startswith("dispatchId=w-001") and ln.endswith("sweepLifecycle=running")
        for ln in record
    )
    # the schema file lists exactly these three optional fields
    props = SCHEMA["properties"]
    assert {k for k in props if k.startswith("sweep")} == {
        "sweepState",
        "sweepAgeSeconds",
    }
    assert set(props["sweepState"]["enum"]) == set(SWEEP_STATES)
    row_props = SCHEMA["definitions"]["row"]["properties"]
    assert {k for k in row_props if k.startswith("sweep")} == {"sweepLifecycle"}
    assert not any(
        k.startswith("sweep")
        for k in (*SCHEMA["required"], *SCHEMA["definitions"]["row"]["required"])
    )  # optional
    if _Validator is not None:
        _Validator(SCHEMA).validate(snapshot)


@pytest.mark.parametrize(
    "case, state, age",
    [
        ("good", "ok", 30),
        ("stale", "stale", 700),
        ("skewed", "skewed", None),
        ("future-within-tolerance", "ok", 0),
        ("no-collected-end", "ok", None),
        ("absent", "none", None),
        ("unavailable", "unavailable", None),
        ("not-configured", "notConfigured", None),
        ("no-read", "unavailable", None),
        ("failed-with-last-good", "unavailable", None),
    ],
)
def test_every_state_of_the_sweep_line_exports_one_enum_value_and_the_right_age(
    fake_clock, case, state, age
):
    clock = fake_clock
    reads = {
        "good": _good(clock, 30),
        "stale": _good(clock, 700),
        "skewed": _good(clock, -3600),
        "future-within-tolerance": _good(clock, -0.4),
        "no-collected-end": _good(clock, 0, collected_end=None),
        "absent": SweepRead(state="ABSENT", reason="no-file", folder="/f"),
        "unavailable": SweepRead(state="UNAVAILABLE", reason="parse", folder="/f"),
        "not-configured": SweepRead(state="NOT_CONFIGURED"),
        "no-read": None,
        "failed-with-last-good": SweepRead(
            state="UNAVAILABLE",
            reason="parse",
            folder="/repo/.dev/sweeps",
            last_good=_good(
                clock, 60, rows={"w-001": SweepRowFacts(lifecycle="running")}
            ),
        ),
    }
    view = _sweep_view(clock, reads[case])
    snapshot = json.loads(snapshot_json(view))
    assert snapshot["sweepState"] == state and state in SWEEP_STATES
    assert snapshot.get("sweepAgeSeconds") == age
    if _Validator is not None:
        _Validator(SCHEMA).validate(
            snapshot
        )  # an age within tolerance is 0, never negative
    if case in ("failed-with-last-good", "absent", "unavailable", "not-configured"):
        # last-good facts are never exported, and a read with no usable rows has none
        assert all(r["sweepLifecycle"] == "unknown" for r in snapshot["rows"])


def test_with_the_sweep_off_none_of_the_three_fields_appears(fake_clock):
    read = _good(fake_clock, 30, rows={"w-001": SweepRowFacts(lifecycle="running")})
    view = _sweep_view(fake_clock, read, show=False)
    assert "sweep" not in record_text(view).lower()
    assert "sweep" not in snapshot_json(view).lower()


def test_step_names_and_pull_request_titles_are_not_exported(fake_clock):
    """Issue 1173: they are shown, never exported."""
    from tests.observe.test_progress_view import (
        progress_doc,
        sweep_read,
        view_of,
    )

    body = progress_doc(fake_clock)
    body["worktrees"][0]["packages"][0]["taskSteps"] = [
        {"id": "1", "name": "SECRET-STEP", "state": "open"}
    ]
    read = sweep_read(fake_clock, body)
    dispatch = view_of(fake_clock, read).all_rows[0].dispatch_id
    read = dataclasses.replace(
        read, rows={dispatch: SweepRowFacts(pr_number=7, pr_title="SECRET-TITLE")}
    )
    view = view_of(fake_clock, read)
    snapshot = snapshot_json(view)
    assert "SECRET-TITLE" not in snapshot and "SECRET-TITLE" not in record_text(view)
    assert "packageKey" in snapshot
    assert "SECRET-STEP" not in snapshot and "SECRET-STEP" not in record_text(view)
    assert "taskSteps" in json.dumps(view.progress.document)  # not changed in place


def test_question_text_is_in_neither_export(fake_clock):
    """Issue 1173: the record and the snapshot both leave the question text out."""
    rows = make_question_rows(1, payload=question_payload("w-001", ASK))
    view = linked_question_view(rows, fake_clock)
    assert "DQ-4711" not in snapshot_json(view)
    assert "DQ-4711" not in record_text(view)
