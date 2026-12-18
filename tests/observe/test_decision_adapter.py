"""The read-only dashboard adapter of the outstanding-decision ledger (issue 989, Task 26;
requirements 10.2, 10.3 and 7.1).

Every view is built with the real fold and the real ``build_view`` over real events written by the
real ``append`` into files under ``tmp_path``; the ``root`` fixture asserts that every writable root
is temporary (M-7). The ``_subprocess_guard`` of ``tests/observe/conftest.py`` is on for every test.
"""

from __future__ import annotations

import ast
import hashlib
import json
from pathlib import Path

import pytest

from superclaude.cli.asks import decision_record
from superclaude.cli.asks.decision_record import MAX_EVENT_BYTES, PIPELINES
from superclaude.cli.observe import adapter as orca_adapter
from superclaude.cli.observe import decision_adapter as da
from superclaude.cli.observe.parse import ASK_CAP, parse_questions
from superclaude.cli.observe.questions import merge_questions
from tests.asks.test_decision_store import ASK, COORD, T2, W, ask_event, close_event
from tests.asks.test_decision_view import (
    OPTIONS,
    aid,
    classified,
    decided,
    flagged,
    hash_of,
    read_all,
    view_of,
)
from tests.observe.conftest import (
    QRUN,
    make_question_envelope,
    make_question_rows,
    question_payload,
)

ADAPTER_PATH = Path(da.__file__)


@pytest.fixture
def root(tmp_path: Path) -> Path:
    path = tmp_path / "worktrees"
    path.mkdir()
    assert (
        tmp_path.resolve() in path.resolve().parents
    )  # every writable root is temporary
    return path


def tree_state(base: Path) -> dict:
    """Every path under ``base`` with the digest of its bytes (a directory has None)."""
    return {
        str(p.relative_to(base)): (
            None if p.is_dir() else hashlib.sha256(p.read_bytes()).hexdigest()
        )
        for p in sorted(base.rglob("*"))
    }


def row_of(rows: list, ask_id: str) -> dict:
    """The row of ``ask_id`` (the view orders by ask time, then ask id)."""
    [row] = [r for r in rows if r["ask_id"] == ask_id]
    return row


def mixed_view(root: Path, **kw) -> dict:
    """Open, answered and classified asks, with flags and Decide results, as one view."""
    pairs = read_all(
        root,
        {
            W: [
                ask_event(
                    1, options=OPTIONS, dispatch="msg_42", run="run_7", question="Q1?"
                ),
                ask_event(2, question="Question 2?\nsecond line"),
                ask_event(3),
                classified(1),
                flagged(1, "unverified_source", "yes, approve it", "r1"),
                decided(2, "quick"),
                decided(2, "deep", answer="master"),
            ],
            # the owner's answer is the Coordinator's own line: the only source a chat closer is
            # released from
            COORD: [close_event("answered", aid(2), "rec2", answer="Ünï 'q'\n done")],
        },
    )
    return view_of(
        pairs,
        history=True,
        scan_at="2026-12-18T09:55:00Z",
        locations={W: (str(root / W), "mirror")},
        **kw,
    )


# ======================================================================== the shared rows


def test_shared_rows_equal_the_view_items(root):
    view = mixed_view(root)
    rows = da.dashboard_rows(view)

    assert [r["ask_id"] for r in rows] == [i["ask_id"] for i in view["items"]]
    assert len(rows) == 3
    for row, item in zip(rows, view["items"], strict=True):
        for name in da.SHARED_FIELDS:
            assert row[name] == item[name], name  # the same field, no second derivation
        if item["answer"] is not None:  # the fold's own time to answer, copied
            detail = row["detail"]
            assert detail["time_to_answer_s"] == item["answer"]["time_to_answer_s"]
            assert (
                detail["time_to_answer_reason"]
                == (item["answer"]["time_to_answer_reason"])
            )
    assert set(da.SHARED_FIELDS) <= set(view["items"][0])
    json.dumps(rows)  # plain data


def test_a_row_shows_the_fields_of_requirements_10_3(root):
    view = mixed_view(root)
    rows = da.dashboard_rows(view)
    first, answered, plain = (row_of(rows, aid(n)) for n in (1, 2, 3))

    assert list(first) == [*da.SHARED_FIELDS] + [
        "question_line",
        "discovered_at",
        "matching_warning",
        "source_freshness",
        "source_aliases",
        "detail",
    ]
    # the exact question and the ordered options, never reworded
    assert first["question"] == "Q1?" and first["options"] == OPTIONS
    assert answered["question"] == "Question 2?\nsecond line"
    assert answered["question_line"] == "Question 2? second line"  # display form only
    assert (first["worktree"], first["session"], first["dispatch"]) == (
        "issue-989",
        "6f1c2d40",
        "msg_42",
    )
    assert first["run"] == "run_7" and first["asked_at"] == "2026-12-17T19:00:00Z"
    assert (
        first["discovered_at"] == da.UNAVAILABLE
    )  # the view item holds no record time
    assert (first["status"], answered["status"]) == ("open", "answered")
    assert (first["category"], first["complexity"]) == ("scope", "small")
    assert (plain["category"], plain["complexity"]) == (None, None)
    assert first["matching_warning"] == {
        "flags": ["unverified_source"],
        "words": ["yes, approve it"],
        "possible_duplicates": [],
    }
    assert first["source_freshness"] == {
        "name": W,
        "path": str(root / W),
        "read_from": "mirror",
        "status": "ok",
        "scan_at": "2026-12-18T09:55:00Z",
        "generated_at": view["generated_at"],
        "complete": True,
        "coverage": [],
    }


def test_the_detail_shows_the_answer_verbatim_with_channel_location_and_time(root):
    rows = da.dashboard_rows(mixed_view(root))
    answered, plain = row_of(rows, aid(2)), row_of(rows, aid(3))

    detail = answered["detail"]
    assert detail["answer"] == "Ünï 'q'\n done"  # exact bytes, never sanitized
    assert detail["channel"] == "chat" and detail["match"] == "bound_code"
    assert detail["location"] == {
        "record_uuid": "rec2",
        "transcript": "/home/coder/.claude/projects/-x/6f1c2d40.jsonl",
    }
    assert detail["answer_at"] == T2
    assert detail["time_to_answer_s"] == 20 * 60 + 41
    assert detail["time_to_answer_reason"] is None
    # an open ask has no answer; that is not a missing measurement
    assert plain["detail"]["answer"] is None and plain["detail"]["channel"] is None


def test_an_ask_without_an_asked_line_is_shown_as_unavailable_not_empty(root):
    view = view_of(
        read_all(root, {COORD: [close_event("answered", ASK, "rec1")]}), history=True
    )
    [row] = da.dashboard_rows(view)

    assert row["question"] is None and row["question_line"] == da.UNAVAILABLE
    assert row["source_freshness"]["name"] == da.UNAVAILABLE
    assert row["source_freshness"]["status"] == da.UNAVAILABLE
    assert row["detail"]["answer"] == "approved"


def test_source_freshness_is_unavailable_when_the_view_has_no_scan_time(root):
    view = view_of(read_all(root, {W: [ask_event(1)]}))
    [row] = da.dashboard_rows(view)

    assert row["source_freshness"]["scan_at"] == da.UNAVAILABLE
    assert row["source_freshness"]["read_from"] == "source"


def test_the_coverage_labels_and_completeness_pass_through(root):
    pairs = read_all(root, {W: [ask_event(1)]})
    [row] = da.dashboard_rows(view_of(pairs, labels=["cursor_behind"]))

    assert row["source_freshness"]["coverage"] == ["cursor_behind"]
    assert row["source_freshness"]["complete"] is False


def test_a_view_of_another_schema_is_refused(root):
    view = view_of(read_all(root, {W: [ask_event(1)]}))
    with pytest.raises(ValueError, match="decisions-view/1"):
        da.dashboard_rows({**view, "schema": "decisions-view/2"})


# ======================================================================== source aliases


def orca_questions(n: int, text: str):
    """Retained Orca question records (the real parser and store) whose payload text is ``text``."""
    rows = make_question_rows(n, payload=question_payload(question=text))
    parsed = parse_questions(make_question_envelope(rows), "ns", 1, QRUN, link=True)
    return merge_questions(None, parsed.rows, 1, False, True, QRUN).records


def test_a_source_alias_maps_only_through_a_proven_mapping(root):
    # two asks and two Orca questions that all carry the same text
    pairs = read_all(
        root,
        {W: [ask_event(1, question="Same?"), ask_event(2, question="Same?")]},
    )
    view = view_of(pairs)
    one, two = orca_questions(2, "Same?")
    assert (
        one.question.ask == two.question.ask == "Same?" == view["items"][0]["question"]
    )

    # equal text and no mapping: nothing joins
    for proven in (None, {}):
        assert all(r["source_aliases"] == [] for r in da.dashboard_rows(view, proven))
        assert da.item_for_question(view, one.key, proven) is None
        assert da.item_for_question(view, two.key, proven) is None

    # a proof joins the one question it names and no other, whatever the text says
    proven = {one.key: aid(2)}
    rows = da.dashboard_rows(view, proven)
    first, second = row_of(rows, aid(1)), row_of(rows, aid(2))
    assert first["source_aliases"] == []
    assert second["source_aliases"] == [{"run": QRUN, "message_id": one.key[1]}]
    assert da.item_for_question(view, one.key, proven)["ask_id"] == aid(2)
    assert da.item_for_question(view, two.key, proven) is None

    # a proof of an ask the view does not hold, or a proven key with other text, joins by proof only
    assert da.item_for_question(view, one.key, {one.key: "ask1:nope"}) is None
    other = orca_questions(1, "A different question?")[0]
    assert da.item_for_question(view, other.key, {other.key: ASK})["ask_id"] == ASK
    assert all(
        r["source_aliases"] == []
        for r in da.dashboard_rows(view, {one.key: "ask1:nope"})
    )


def test_two_proven_keys_for_one_ask_are_both_listed_in_a_stable_order(root):
    view = view_of(read_all(root, {W: [ask_event(1)]}))
    one, two = orca_questions(2, "x")
    [row] = da.dashboard_rows(view, {two.key: ASK, one.key: ASK})

    assert [a["message_id"] for a in row["source_aliases"]] == sorted(
        [one.key[1], two.key[1]]
    )


# ================================================================== missing measurements


def test_missing_measurements_show_as_unavailable_and_never_as_zero(root):
    empty = decided(1, "deep")
    empty.update(answer=None, tokens=None, seconds=None, result_ref=None, status=None)
    zero = decided(1, "standard")
    zero.update(tokens=0, seconds=0, answer="")
    pairs = read_all(root, {W: [ask_event(1), empty, zero]})

    [row] = da.dashboard_rows(view_of(pairs, decided=True))

    pipelines = row["detail"]["pipelines"]
    assert [p["pipeline"] for p in pipelines] == list(
        PIPELINES
    )  # quick, standard, deep
    quick, standard, deep = pipelines
    for name in ("status", "recommendation", "tokens", "seconds", "result_ref"):
        assert deep[name] == da.UNAVAILABLE and deep[name] != 0 and deep[name] != ""
    # a real zero and a real empty answer are measurements, not missing
    assert standard["tokens"] == 0 and standard["tokens"] is not da.UNAVAILABLE
    assert standard["seconds"] == 0 and standard["recommendation"] == ""
    # no result at all for a pipeline: every field is unavailable, the result is not a row of zeros
    for name in ("config", "attempt", "status", "recommendation", "tokens", "seconds"):
        assert quick[name] == da.UNAVAILABLE
    assert quick["event_id"] is None
    json.dumps(row)


def test_results_that_are_present_are_copied_and_kept_per_pipeline(root):
    pairs = read_all(
        root,
        {W: [ask_event(1), decided(1, "quick"), decided(1, "deep", answer="master")]},
    )
    [row] = da.dashboard_rows(view_of(pairs, decided=True))

    quick, standard, deep = row["detail"]["pipelines"]
    assert (quick["recommendation"], quick["tokens"], quick["seconds"]) == (
        "integration",
        120,
        4.5,
    )
    assert deep["recommendation"] == "master" and deep["status"] == "succeeded"
    assert quick["by"] == "decide:test" and quick["event_id"].startswith("decided:")
    assert standard["recommendation"] == da.UNAVAILABLE  # the pipeline never ran


def test_decide_results_hidden_by_the_view_show_as_unavailable(root):
    # build_view hides the Decide results of an open ask unless asked: the adapter adds nothing
    pairs = read_all(root, {W: [ask_event(1), decided(1, "quick")]})
    [row] = da.dashboard_rows(view_of(pairs))

    assert all(p["tokens"] == da.UNAVAILABLE for p in row["detail"]["pipelines"])


# ===================================================================== no Orca call at all


def test_no_orca_call_is_made(root, monkeypatch):
    calls: list[str] = []

    def trap(name):
        def refuse(*args, **kwargs):
            calls.append(name)
            raise AssertionError(f"{name} was called")

        return refuse

    import os
    import shutil
    import subprocess

    for owner, names in (
        (subprocess, ("Popen", "run", "call", "check_call", "check_output")),
        (os, ("system", "popen", "execvp", "spawnvp")),
        (shutil, ("which",)),
        (
            orca_adapter,
            ("production_runner", "_find_orca", "build_argv", "build_question_argv"),
        ),
        (orca_adapter.LiveSource, ("discover", "read_pages", "read_questions")),
    ):
        for name in names:
            monkeypatch.setattr(owner, name, trap(f"{owner.__name__}.{name}"))

    view = mixed_view(root)
    one, two = orca_questions(2, "Q1?")
    rows = da.dashboard_rows(view, {one.key: aid(1)})
    da.item_for_question(view, two.key, {})
    good = {
        "project_id": "p",
        "worktree": "issue-989",
        "ask_id": aid(1),
        "expected_payload_hash": hash_of(1),
        "response_id": "r1",
        "answer": "yes",
    }
    da.submit_answer(good, view, authenticated=True)
    monkeypatch.setattr(decision_record, "DASHBOARD_ANSWERS_RELEASED", True)
    da.submit_answer(good, view, authenticated=True)

    assert rows and calls == []


def test_the_adapter_module_imports_nothing_that_can_call_orca_or_write():
    tree = ast.parse(ADAPTER_PATH.read_text(encoding="utf-8"))
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            imported.add(node.module or "")
            imported.update(f"{node.module}.{a.name}" for a in node.names)
    assert not imported & {"subprocess", "os", "shutil", "pathlib", "io", "tempfile"}
    assert "superclaude.cli.observe.adapter" not in imported  # the one edge to Orca
    assert not [i for i in imported if i.startswith("superclaude.cli.engine")]
    # no call that opens, writes or flips anything
    called = {
        n.func.attr if isinstance(n.func, ast.Attribute) else getattr(n.func, "id", "")
        for n in ast.walk(tree)
        if isinstance(n, ast.Call)
    }
    assert not called & {
        "open",
        "write",
        "write_text",
        "write_bytes",
        "mkdir",
        "unlink",
    }
    # it reads the release flag and never assigns it
    for node in ast.walk(tree):
        if isinstance(node, (ast.Assign, ast.AugAssign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            assert not [
                t
                for t in targets
                if getattr(t, "attr", getattr(t, "id", ""))
                == "DASHBOARD_ANSWERS_RELEASED"
            ]


# ============================================================== the ledger-answer/1 contract

GOOD = {
    "project_id": "github:ironbellyorg/ironclaude",
    "worktree": "issue-989",
    "ask_id": aid(1),
    "expected_payload_hash": hash_of(1),
    "response_id": "resp-0001",
    "answer": "integration",
}


def test_the_ledger_answer_shape_and_result_values_are_specified():
    assert da.ANSWER_SCHEMA == "ledger-answer/1"
    assert da.RESULTS == (
        "applied",
        "ambiguous",
        "stale",
        "unauthorized",
        "unavailable",
        "oversized",
    )
    assert da.ANSWER_REQUIRED + da.ANSWER_OPTIONAL == (
        "project_id",
        "worktree",
        "ask_id",
        "expected_payload_hash",
        "response_id",
        "answer",
        "selected_options",
    )
    assert list(da.LedgerAnswer.__dataclass_fields__) == list(
        da.ANSWER_REQUIRED + da.ANSWER_OPTIONAL
    )
    # the refusal of the unreleased path is the CLI's token, none of the six values
    assert da.NOT_RELEASED == "dashboard_not_released"
    assert da.NOT_RELEASED not in da.RESULTS and da.INVALID not in da.RESULTS


def test_validate_answer_accepts_the_shape_and_names_what_is_wrong():
    ok = da.validate_answer(GOOD)
    assert ok == da.LedgerAnswer(**GOOD) and ok.selected_options is None
    assert da.validate_answer(
        {**GOOD, "selected_options": [0, 2]}
    ).selected_options == (
        0,
        2,
    )
    assert (
        da.validate_answer({**GOOD, "answer": ""}).answer == ""
    )  # the text is the person's

    assert da.validate_answer([GOOD]) == "not_object"
    for key in da.ANSWER_REQUIRED:
        broken = {k: v for k, v in GOOD.items() if k != key}
        assert da.validate_answer(broken) == f"missing_field:{key}"
    assert da.validate_answer({**GOOD, "actor": "x"}) == "unknown_field:actor"
    for key in ("project_id", "worktree", "ask_id", "response_id"):
        assert da.validate_answer({**GOOD, key: ""}) == f"bad_field:{key}"
        assert da.validate_answer({**GOOD, key: 7}) == f"bad_field:{key}"
    assert da.validate_answer({**GOOD, "answer": None}) == "bad_field:answer"
    for bad_hash in ("abc", "G" * 64, "A" * 64, hash_of(1) + "0"):
        assert da.validate_answer({**GOOD, "expected_payload_hash": bad_hash}) == (
            "bad_field:expected_payload_hash"
        )
    for bad in ("0", [True], [-1], [1.5], ["0"]):
        assert da.validate_answer({**GOOD, "selected_options": bad}) == (
            "bad_field:selected_options"
        )


def test_a_gated_answer_is_refused_and_writes_nothing_while_the_flag_is_false(
    root, tmp_path
):
    view = mixed_view(root)
    assert decision_record.DASHBOARD_ANSWERS_RELEASED is False
    before = tree_state(tmp_path)
    assert W in {
        Path(p).name for p in before
    }  # the ledger files are there to be compared

    inputs = [
        GOOD,
        {**GOOD, "selected_options": [0]},
        {**GOOD, "expected_payload_hash": hash_of(9)},  # would be stale if released
        {**GOOD, "answer": "x" * (MAX_EVENT_BYTES + 1)},  # would be oversized
        {"nonsense": 1},
        [],
        None,
    ]
    for raw in inputs:
        for authenticated in (False, True):
            result = da.submit_answer(raw, view, authenticated=authenticated)
            assert result.result == "dashboard_not_released"
            assert result.result not in da.RESULTS  # never applied, never a close
            assert result.event_id is None

    assert tree_state(tmp_path) == before  # no ledger line, no file, no folder
    assert (
        decision_record.DASHBOARD_ANSWERS_RELEASED is False
    )  # the adapter never flips it


def test_the_flag_is_read_at_call_time_and_the_later_validation_path_is_specified(
    root, tmp_path, monkeypatch
):
    pairs = read_all(root, {W: [ask_event(1)]})
    view = view_of(pairs)
    before = tree_state(tmp_path)

    def submit(raw, **kw):
        return da.submit_answer(raw, view, **kw)

    assert submit(GOOD, authenticated=True).result == "dashboard_not_released"
    monkeypatch.setattr(
        decision_record, "DASHBOARD_ANSWERS_RELEASED", True
    )  # test only

    # stale: the client saw another payload hash (the hash_mismatch case)
    stale = submit({**GOOD, "expected_payload_hash": hash_of(9)}, authenticated=True)
    assert (stale.result, stale.reason) == ("stale", "hash_mismatch")
    # unauthorized: no released authentication proof
    assert submit(GOOD).result == "unauthorized"
    assert submit(GOOD, authenticated=False).result == "unauthorized"
    # oversized: the answer alone cannot fit one event line; equality is allowed
    fits = {**GOOD, "answer": "é" * (MAX_EVENT_BYTES // 2)}
    assert len(fits["answer"].encode()) == MAX_EVENT_BYTES
    assert submit(fits, authenticated=True).result == "unavailable"
    over = {**GOOD, "answer": fits["answer"] + "x"}
    assert submit(over, authenticated=True).result == "oversized"
    # a request that is not ledger-answer/1, and an ask the view does not hold
    assert submit({"nonsense": 1}, authenticated=True).result == "invalid_request"
    assert (
        submit({**GOOD, "ask_id": "ask1:nope"}, authenticated=True).result
        == "unavailable"
    )
    # every refusal echoes the response id so a retry repeats it
    assert stale.response_id == GOOD["response_id"]

    # a request that passes everything still applies nothing: no canonical writer is connected
    last = submit(GOOD, authenticated=True)
    assert (last.result, last.event_id) == ("unavailable", None)
    assert last.result != "applied"
    assert tree_state(tmp_path) == before

    monkeypatch.setattr(decision_record, "DASHBOARD_ANSWERS_RELEASED", False)
    assert submit(GOOD, authenticated=True).result == "dashboard_not_released"


# ====================================================================== the 400 character cap


@pytest.mark.parametrize(
    "text",
    [
        "short?",
        "q" * ASK_CAP,
        "q" * (ASK_CAP + 1),
        "é" * 1000,
        "line one\nline two\r\nline three " + "z" * 500,
        "  padded  ",
        "\x1b[31mred\x1b[0m " + "w" * 450 + "\u202eend",
    ],
)
def test_the_question_line_is_cut_exactly_as_the_observer_cuts_a_payload_question(text):
    rows = make_question_rows(1, payload=question_payload(question=text))
    parsed = parse_questions(make_question_envelope(rows), "ns", 1, QRUN, link=True)
    expected = parsed.rows[0].ask

    assert da.question_line(text) == expected
    assert len(da.question_line(text)) <= ASK_CAP


def test_the_cap_is_400_characters_and_a_cut_text_ends_in_dots(root):
    assert ASK_CAP == 400
    exactly, one_over = da.question_line("q" * 400), da.question_line("q" * 401)
    assert exactly == "q" * 400
    assert one_over == "q" * 397 + "..." and len(one_over) == 400

    long_text = "Is this the whole question? " * 40
    view = view_of(read_all(root, {W: [ask_event(1, question=long_text)]}))
    [row] = da.dashboard_rows(view)
    assert row["question"] == long_text  # the exact question is never cut
    assert (
        row["question_line"] == da.question_line(long_text)
        and len(row["question_line"]) == 400
    )


@pytest.mark.parametrize("text", [None, "", "   ", "\x1b[0m", 5])
def test_no_displayable_text_is_unavailable_like_an_unreadable_payload(text):
    assert da.question_line(text) == da.UNAVAILABLE
    if isinstance(text, str):
        rows = make_question_rows(1, payload=question_payload(question=text))
        parsed = parse_questions(make_question_envelope(rows), "ns", 1, QRUN, link=True)
        assert str(parsed.rows[0].ask) == "UNKNOWN"  # the observer's own "not given"
