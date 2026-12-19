"""Matching an owner's words to an open ask (issue 989): machine markers, bound codes, codes.

Acceptance check L of the requirements (section 14.3) and the machine-record half of check K.
The end of the file holds Task 10: the selection-answer path (check M, on a STAND-IN result
shape: the tests marked ``@pytest.mark.stand_in``, see the note there) and the worker-session
flags (check C).
"""

from __future__ import annotations

import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import decision_commands as dc
from superclaude.cli.asks import decision_ingest as di
from superclaude.cli.asks import decision_match as dm
from superclaude.cli.asks import decision_store as ds
from superclaude.cli.asks.commands import asks_group
from superclaude.cli.asks.decision_fold import fold
from superclaude.cli.asks.decision_match import (
    Binding,
    bind_codes,
    check_hash,
    refuse_machine_record,
    short_code,
)
from superclaude.cli.asks.decision_store import read_source
from superclaude.cli.asks.relay import format_body
from superclaude.cli.asks.store import payload_hash
from superclaude.cli.sweep import asks as detector
from tests.asks.test_decision_rollup import FakeGit, porcelain
from tests.asks.test_decision_store import ask_event, close_event, write_source

ID_A = "ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"
ID_B = "ask1:6f1c2d40:rec:11112222-3333-4444-5555-666677778888#0"
QUESTION_A = "Which branch should the fix go to?"
ASK_A = {
    "ask_id": ID_A,
    "code": "q-ab12cd",
    "question": QUESTION_A,
    "payload_hash": payload_hash(
        {"kind": "marker", "question": QUESTION_A, "options": []}
    ),
}
ASK_B = {
    "ask_id": ID_B,
    "code": "q-cd34ef",
    "question": "Skip the flaky test?",
    "payload_hash": "b" * 64,
}
OPEN = [ASK_A, ASK_B]


def answers(
    text: str, asks: list[dict] | None = None
) -> list[tuple[str, str, str, bool]]:
    return [
        (b.ask_id or "", b.result, b.answer, b.shared_span)
        for b in bind_codes(text, OPEN if asks is None else asks)
    ]


# ------------------------------------------------------ bound codes (check L)


def test_a_code_with_a_question_for_a_span_closes_nothing() -> None:
    assert answers("q-ab12cd: which branch?") == [
        (ID_A, "context_request", "which branch?", False)
    ]


def test_two_codes_in_one_record_give_two_answers_with_their_own_spans() -> None:
    assert answers("q-ab12cd: main. q-cd34ef: skip it") == [
        (ID_A, "answer", "main.", False),
        (ID_B, "answer", "skip it", False),
    ]


def test_codes_listed_together_share_one_span() -> None:
    assert answers("q-ab12cd and q-cd34ef: approved") == [
        (ID_A, "answer", "approved", True),
        (ID_B, "answer", "approved", True),
    ]
    assert answers("q-ab12cd, q-cd34ef: approved") == [
        (ID_A, "answer", "approved", True),
        (ID_B, "answer", "approved", True),
    ]


def test_a_mention_gives_nothing() -> None:
    assert answers("see q-ab12cd") == []
    assert answers("> q-ab12cd: main") == []
    assert answers("```\nq-ab12cd: main\n```") == []
    assert answers("~~~\nq-ab12cd: main\n~~~\nno code here") == []


def test_a_bound_code_after_a_fence_still_binds() -> None:
    text = "```\nq-ab12cd: inside\n```\nq-cd34ef: outside"
    assert answers(text) == [(ID_B, "answer", "outside", False)]


@pytest.mark.parametrize(
    ("text", "span"),
    [
        ("q-ab12cd = main", "main"),
        ("q-ab12cd - main", "main"),
        ("q-ab12cd main", "main"),
        ("first line\nq-ab12cd: main\nand more", "main\nand more"),
        ("  q-ab12cd:   use main  ", "use main"),
    ],
)
def test_the_binding_forms_and_the_span_to_the_end(text: str, span: str) -> None:
    assert answers(text) == [(ID_A, "answer", span, False)]


@pytest.mark.parametrize(
    "text",
    ["q-ab12cd", "q-ab12cd:", "q-ab12cd: continue", "q-ab12cd: Go on.", "q-ab12cd: ?"],
)
def test_an_empty_span_and_a_nudge_are_a_context_request(text: str) -> None:
    (only,) = bind_codes(text, OPEN)
    assert only.result == "context_request"


def test_codes_listed_together_with_no_span_are_a_context_request() -> None:
    results = [b.result for b in bind_codes("q-ab12cd and q-cd34ef:", OPEN)]
    assert results == ["context_request", "context_request"]


@pytest.mark.parametrize(
    "text",
    [
        "q-ab12cd:\nq-cd34ef: main",
        "q-ab12cd: q-cd34ef: main",
        "q-ab12cd =\nq-cd34ef: main",
    ],
)
def test_a_code_with_its_own_delimiter_and_no_words_is_not_given_the_next_span(
    text: str,
) -> None:
    # Review F1.1: an empty span is a context request and never joins a shared group.
    first, second = bind_codes(text, OPEN)
    assert (first.ask_id, first.result, first.answer, first.shared_span) == (
        ID_A,
        "context_request",
        "",
        False,
    )
    assert (second.ask_id, second.result, second.answer, second.shared_span) == (
        ID_B,
        "answer",
        "main",
        False,
    )


def test_an_unbound_second_code_is_part_of_the_first_span() -> None:
    assert answers("q-ab12cd and q-cd34ef") == [(ID_A, "answer", "and q-cd34ef", False)]


def test_a_code_of_no_open_ask_ends_the_span_but_gives_no_binding() -> None:
    assert answers("q-ab12cd: main q-ffffff: other") == [
        (ID_A, "answer", "main", False)
    ]
    assert answers("q-ffffff: main") == []


def test_a_code_matching_two_open_asks_is_ambiguous() -> None:
    twin = {**ASK_B, "code": "q-ab12cd"}
    (only,) = bind_codes("q-ab12cd: main", [ASK_A, twin])
    assert only.result == "ambiguous_code"
    assert only.ask_id is None
    assert only.candidates == (ID_A, ID_B)
    assert only.answer == "main"


def test_a_code_inside_a_longer_word_is_not_a_code() -> None:
    assert answers("q-ab12cdef: main") == []
    assert answers("xq-ab12cd: main") == []


# --------------------------------------------------------------- short code


def test_short_code_is_q_plus_six_hex_of_the_ask_id_hash() -> None:
    digest = hashlib.sha256(ID_A.encode("utf-8")).hexdigest()
    assert short_code(ID_A, set()) == f"q-{digest[:6]}"
    assert short_code(ID_A, {"q-000000"}) == f"q-{digest[:6]}"


def test_a_collision_lengthens_the_code_to_eight_hex() -> None:
    digest = hashlib.sha256(ID_A.encode("utf-8")).hexdigest()
    first = short_code(ID_A, set())
    assert short_code(ID_A, {first}) == f"q-{digest[:8]}"
    assert short_code(ID_A, {first}).startswith(first)


# ------------------------------------------------------------ machine markers


def test_the_constant_holds_the_detector_prefixes_and_the_system_markers() -> None:
    assert set(detector.MACHINE_PREFIXES) <= set(dm.MACHINE_PREFIXES)
    for marker in ("[ASK-RELAY]", "[SWEEP-CHANGE]", "[COORD-TYPED]"):
        assert marker in dm.MACHINE_PREFIXES


@pytest.mark.parametrize("prefix", dm.MACHINE_PREFIXES)
def test_a_record_starting_with_a_member_is_refused(prefix: str) -> None:
    assert (
        refuse_machine_record(f"  \n{prefix} q-ab12cd: main", ASK_A) == "machine_record"
    )


@pytest.mark.parametrize(
    "text",
    [
        "You have 3 orchestration messages. Run `orca orchestration check --run run_1`.",
        "\nYou have 1 orchestration message. Run `orca orchestration check`.",
        "You have 1 new orchestration message after delivery delivery_1, which you have not "
        "acknowledged.",
    ],
)
def test_an_orca_notice_header_is_refused(text: str) -> None:
    assert refuse_machine_record(text, ASK_A) == "machine_record"


@pytest.mark.parametrize("marker", ["[ASK-RELAY]", "[SWEEP-CHANGE]"])
def test_a_relay_or_wake_marker_anywhere_is_refused(marker: str) -> None:
    text = f"thanks, see below\n{marker} x\nq-ab12cd: main"
    assert refuse_machine_record(text, ASK_A) == "machine_record"


def test_a_delivered_relay_record_is_refused_and_an_owner_record_answers() -> None:
    """Check K: the shape of a delivered relay (leading LF, notice header, human, typed)."""
    row = {
        "ask_id": ID_A,
        "kind": "marker",
        "row_id": "r1",
        "first_seen": "2026-12-17T19:10:05Z",
        "question": QUESTION_A,
        "options": [],
    }
    delivered = {
        "type": "user",
        "uuid": "u-relay",
        "origin": {"kind": "human"},
        "promptSource": "typed",
        "turnOrigin": "human",
        "isMeta": None,
        "message": {
            "role": "user",
            "content": "\nYou have 1 orchestration message. Run `orca orchestration check`.\n\n"
            + format_body(row),
        },
    }
    text = delivered["message"]["content"]
    assert detector._is_human_reply(delivered)  # the detector alone cannot tell
    assert refuse_machine_record(text, ASK_A) == "machine_record"
    assert refuse_machine_record(format_body(row), ASK_A) == "machine_record"

    owner = "q-ab12cd: use main"
    assert refuse_machine_record(owner, ASK_A) is None
    (only,) = bind_codes(owner, OPEN)
    assert (only.result, only.answer, only.ask_id) == ("answer", "use main", ID_A)


def test_the_question_text_or_ask_id_outside_a_bound_span_is_refused() -> None:
    assert (
        refuse_machine_record(f"{QUESTION_A}\nq-ab12cd: main", ASK_A)
        == "machine_record"
    )
    assert refuse_machine_record(f"re {ID_A}: main", ASK_A) == "machine_record"
    assert refuse_machine_record(f"main, for: {QUESTION_A}", ASK_A) == "machine_record"


def test_the_question_text_inside_a_bound_span_is_allowed() -> None:
    text = f"q-ab12cd: you asked {QUESTION_A} and the answer is main"
    assert refuse_machine_record(text, ASK_A) is None


def test_ordinary_owner_words_are_not_refused() -> None:
    assert refuse_machine_record("main", ASK_A) is None
    assert refuse_machine_record("q-ab12cd and q-cd34ef: approved", ASK_A) is None
    assert refuse_machine_record("main", None) is None


# ---------------------------------------------------------------- stale hash


def test_a_stale_payload_hash_is_a_hash_mismatch_never_an_answer() -> None:
    (binding,) = bind_codes("q-ab12cd: main", OPEN)
    assert binding.result == "answer"
    assert check_hash(binding, ASK_A, ASK_A["payload_hash"]) == binding

    stale = check_hash(binding, ASK_A, "0" * 64)
    assert isinstance(stale, Binding)
    assert stale.result == "hash_mismatch"
    assert stale.answer == "main"  # the verbatim words stay for the flag
    assert check_hash(binding, ASK_A, None).result == "hash_mismatch"


def test_a_hash_check_leaves_a_context_request_alone() -> None:
    (binding,) = bind_codes("q-ab12cd: which branch?", OPEN)
    assert check_hash(binding, ASK_A, "0" * 64) == binding


# ===================== Task 10: the selection-answer path (check M) and worker flags (check C)
#
# STAND-IN FIXTURE (requirements open item O-2). The shape of a successful AskUserQuestion result
# has not been captured from a live transcript: the repository holds none (the only selection
# result in the tests is the stub ``"content": "ok"`` of tests/sweep/test_asks.py:65, and the paid
# test tests/paid/test_terminal_asks_real.py never reads one). ``STAND_IN_RESULT`` is the wording
# the host is believed to use, written from memory. A successful result below is built in one of
# two stand-in ways: through ``STAND_IN_RESULT`` (directly or through ``pairs()``), or as a bare
# label such as "master" or "Yes".
#
# What the code enforces: a result whose ``is_error`` is not ``True`` can be built only through
# ``block()`` here or ``tool_result()`` in test_decision_authority.py. Both refuse unless the test
# carries ``@pytest.mark.stand_in``, which tests/asks/conftest.py registers.
# ``uv run pytest tests/asks -m stand_in --collect-only -q`` lists those tests. They stay
# stand-ins until a live capture replaces ``STAND_IN_RESULT`` and the bare labels.

STAND_IN_RESULT = (
    "User has answered your questions: {pairs}. "
    "You can now continue with the user's answers in mind."
)
SESSION = "6f1c2d40"
TRANSCRIPT = f"/home/coder/.claude/projects/-x/{SESSION}.jsonl"
AT = "2026-12-18T09:00:00Z"
SEL_ID = f"ask1:{SESSION}:tu:toolu_sel"
DSP_ID = f"ask1:{SESSION}:tu:toolu_dsp"
MARK_1 = f"ask1:{SESSION}:rec:aaaa1111#0"
MARK_2 = f"ask1:{SESSION}:rec:bbbb2222#0"
Q_BRANCH = "Which branch should the fix target?"
BRANCHES = [
    {"label": "integration", "description": "the testing branch"},
    {"label": "master", "description": "the production branch"},
]


def make_ask(ask_id: str, kind: str, question: str, options=None, **extra) -> dict:
    options = options or []
    return {
        "ask_id": ask_id,
        "kind": kind,
        "question": question,
        "options": options,
        "code": short_code(ask_id, set()),
        "payload_hash": payload_hash(
            {"kind": kind, "question": question, "options": options}
        ),
        **extra,
    }


SELECTION = make_ask(SEL_ID, "selection", Q_BRANCH, BRANCHES)


def pairs(*chosen: tuple[str, str]) -> str:
    return STAND_IN_RESULT.format(
        pairs=", ".join(f'"{q}"="{label}"' for q, label in chosen)
    )


def require_stand_in(is_error) -> None:
    """Refuse to build a result that is not an error outside a test marked ``stand_in``."""
    if is_error is not True:
        assert os.environ.get("ASKS_TEST_STAND_IN") == "1", (
            "this test builds a successful result, a stand-in for an unverified shape: "
            "mark it @pytest.mark.stand_in"
        )


def block(content, tool_use_id: str = "toolu_sel", **extra) -> dict:
    require_stand_in(extra.get("is_error"))
    return {
        "type": "tool_result",
        "tool_use_id": tool_use_id,
        "content": content,
        **extra,
    }


def answer_of(result) -> dict:
    assert isinstance(result, di.Answer), result
    return result.event


def flag_of(result) -> dict:
    assert isinstance(result, di.Flag), result
    return result.event


def read(ask: dict, content, **extra):
    return di.selection_answer(
        block(content, **extra), ask, transcript=TRANSCRIPT, at=AT, evidence_at=AT
    )


def stays_open_after(tmp_path: Path, asks: list[dict], events: list[dict]):
    """Write the asks and ``events`` to a temporary source and fold them."""
    root = tmp_path / "worktrees"
    root.mkdir()
    assert (
        tmp_path.resolve() in root.resolve().parents
    )  # every writable root is temporary
    asked = [
        ask_event(
            n,
            ask_id=a["ask_id"],
            event_id=f"asked:{a['ask_id']}",
            code=a["code"],
            kind=a["kind"],
            question=a["question"],
            options=a["options"],
            payload_hash=a["payload_hash"],
        )
        for n, a in enumerate(asks, 1)
    ]
    written = [{**e, "by": di.BY} for e in events]
    path = write_source(root, "issue-989.jsonl", [*asked, *written])
    return fold([("issue-989.jsonl", read_source(path))])


@pytest.mark.stand_in
def test_a_stand_in_result_naming_a_listed_label_answers_with_only_that_label(
    tmp_path: Path,
) -> None:
    text = pairs((Q_BRANCH, "integration"))
    event = answer_of(read(SELECTION, text))
    assert event["event"] == "answered"
    assert event["answer"] == "integration"  # the label, never the whole result text
    assert (event["channel"], event["match"]) == ("selection", "tool_result")
    assert event["selected_options"] == [0]
    assert event["payload_hash"] == SELECTION["payload_hash"]
    assert event["evidence"] == {"tool_use_id": "toolu_sel", "transcript": TRANSCRIPT}
    assert event["evidence_at"] == AT
    assert event["event_id"] == f"answered:{SEL_ID}:tu:toolu_sel"
    out = stays_open_after(tmp_path, [SELECTION], [event])
    assert out.outstanding == []
    (done,) = out.resolved
    assert (done.answer, done.channel, done.by, done.match, done.status) == (
        "integration",
        "selection",
        "engine:asks",
        "tool_result",
        "answered",
    )
    assert [f.name for f in out.flags] == []


@pytest.mark.stand_in
def test_a_stand_in_second_label_gives_its_own_index() -> None:
    event = answer_of(read(SELECTION, pairs((Q_BRANCH, "master"))))
    assert (event["answer"], event["selected_options"]) == ("master", [1])


@pytest.mark.stand_in
def test_a_stand_in_bare_label_closes_a_single_question_ask() -> None:
    assert answer_of(read(SELECTION, "master"))["answer"] == "master"
    assert answer_of(read(SELECTION, "  master\n"))["answer"] == "master"


@pytest.mark.parametrize(
    "extra",
    [
        {"is_error": True},
        pytest.param(
            {"is_error": "true"}, marks=pytest.mark.stand_in
        ),  # not a true error
    ],
)
def test_an_is_error_result_stays_open_and_flagged_even_when_it_names_a_label(
    tmp_path: Path, extra: dict
) -> None:
    text = pairs((Q_BRANCH, "integration"))
    event = flag_of(read(SELECTION, text, **extra))
    assert event["reason"] == "selection_not_answered"
    assert event["words"] == text  # the whole result text
    assert event["candidates"] == [SEL_ID]
    assert event["evidence"] == {"tool_use_id": "toolu_sel", "transcript": TRANSCRIPT}
    assert event["event_id"] == f"flagged:selection_not_answered:{SEL_ID}:tu:toolu_sel"
    out = stays_open_after(tmp_path, [SELECTION], [event])
    assert [r.ask_id for r in out.outstanding] == [SEL_ID] and out.resolved == []


@pytest.mark.parametrize(
    ("content", "extra"),
    [
        ("The user doesn't want to proceed with this tool use.", {"is_error": True}),
        ("[Request interrupted by user for tool use]", {"is_error": True}),
        pytest.param("The user dismissed the question", {}, marks=pytest.mark.stand_in),
        pytest.param("", {}, marks=pytest.mark.stand_in),
        pytest.param(None, {}, marks=pytest.mark.stand_in),
        pytest.param([], {}, marks=pytest.mark.stand_in),
        pytest.param([{"type": "image"}], {}, marks=pytest.mark.stand_in),
        pytest.param(
            [{"type": "text", "text": "integration and master"}],
            {},
            marks=pytest.mark.stand_in,
        ),
    ],
)
def test_a_rejection_interrupt_or_unreadable_result_flags_and_closes_nothing(
    content, extra: dict
) -> None:
    event = flag_of(read(SELECTION, content, **extra))
    assert (event["reason"], event["ask_id"]) == ("selection_not_answered", SEL_ID)


@pytest.mark.stand_in
def test_a_list_result_with_a_listed_label_is_read_like_text() -> None:
    parts = [{"type": "text", "text": pairs((Q_BRANCH, "integration"))}]
    assert answer_of(read(SELECTION, parts))["answer"] == "integration"


@pytest.mark.parametrize(
    "text",
    [
        pairs((Q_BRANCH, "the release branch")),  # a free-text answer, no listed label
        pairs((Q_BRANCH, "Integration")),  # not an exact label
        pairs(
            ("Some other question?", "integration")
        ),  # bound to no question of the ask
        pairs(
            (Q_BRANCH, "integration"), (Q_BRANCH, "master")
        ),  # two labels for one question
        f"{pairs((Q_BRANCH, 'integration'))} {pairs((Q_BRANCH, 'integration'))}",  # repeated
        "I think integration is best",  # a label inside a sentence
    ],
)
@pytest.mark.stand_in
def test_a_successful_stand_in_result_naming_no_listed_label_stays_open_and_flagged(
    tmp_path: Path, text: str
) -> None:
    event = flag_of(read(SELECTION, text))
    assert (event["reason"], event["words"]) == ("selection_not_answered", text)
    out = stays_open_after(tmp_path, [SELECTION], [event])
    assert [r.ask_id for r in out.outstanding] == [SEL_ID] and out.resolved == []


Q_ONE, Q_TWO = "Ship it?", "Delete the old files?"
YES_NO = [
    {"label": "Yes", "description": "go"},
    {"label": "No", "description": "stop"},
]
YES_MAYBE = [
    {"label": "Yes", "description": "go"},
    {"label": "Maybe", "description": "later"},
]
TWO_QUESTIONS = make_ask(
    SEL_ID,
    "selection",
    f"{Q_ONE}\n{Q_TWO}",
    YES_NO + YES_MAYBE,
    questions=[
        {"question": Q_ONE, "options": YES_NO},
        {"question": Q_TWO, "options": YES_MAYBE},
    ],
)


@pytest.mark.stand_in
def test_two_questions_both_offering_yes_are_not_closed_by_an_unbound_yes(
    tmp_path: Path,
) -> None:
    for text in ("Yes", pairs((Q_ONE, "Yes")), pairs((Q_TWO, "Yes")), "Yes, Yes"):
        event = flag_of(read(TWO_QUESTIONS, text))
        assert (event["reason"], event["words"]) == ("selection_not_answered", text)
    out = stays_open_after(tmp_path, [TWO_QUESTIONS], [event])
    assert [r.ask_id for r in out.outstanding] == [SEL_ID] and out.resolved == []


@pytest.mark.stand_in
def test_two_questions_each_bound_to_its_label_give_one_answer_with_both_labels() -> (
    None
):
    text = pairs((Q_ONE, "Yes"), (Q_TWO, "Maybe"))
    event = answer_of(read(TWO_QUESTIONS, text))
    assert event["answer"] == "Yes\nMaybe"
    assert event["selected_options"] == [
        0,
        3,
    ]  # indices into the ask's flat option list
    assert event["event_id"] == f"answered:{SEL_ID}:tu:toolu_sel"


@pytest.mark.stand_in
def test_a_question_list_that_does_not_match_the_asked_options_is_not_read() -> None:
    wrong = {**TWO_QUESTIONS, "options": YES_NO}
    event = flag_of(read(wrong, pairs((Q_ONE, "Yes"), (Q_TWO, "Maybe"))))
    assert event["reason"] == "selection_not_answered"
    same = make_ask(
        SEL_ID,
        "selection",
        "x",
        YES_NO + YES_NO,
        questions=[
            {"question": "same?", "options": YES_NO},
            {"question": "same?", "options": YES_NO},
        ],
    )
    assert isinstance(
        read(same, pairs(("same?", "Yes"))), di.Flag
    )  # one text, two questions


@pytest.mark.stand_in
def test_a_multi_select_result_is_not_read_in_version_one() -> None:
    multi = {**SELECTION, "multi_select": True}
    assert isinstance(read(multi, pairs((Q_BRANCH, "integration"))), di.Flag)


@pytest.mark.stand_in
def test_a_stand_in_label_listed_twice_in_one_question_is_ambiguous() -> None:
    twin = make_ask(SEL_ID, "selection", "Pick?", YES_NO + YES_NO[:1])
    assert isinstance(read(twin, pairs(("Pick?", "Yes"))), di.Flag)
    assert isinstance(read(twin, "Yes"), di.Flag)
    assert answer_of(read(twin, "No"))["selected_options"] == [1]


@pytest.mark.parametrize(
    "case",
    ["other tool use", "not a result", "marker ask", "dispatch ask", "file ask"],
)
@pytest.mark.stand_in
def test_a_block_that_is_not_the_asks_own_selection_result_is_ignored(
    case: str,
) -> None:
    ask, blk = SELECTION, block("integration")
    if case == "other tool use":
        blk = block("integration", tool_use_id="toolu_other")
    elif case == "not a result":
        blk = {"type": "text", "text": "integration", "tool_use_id": "toolu_sel"}
    elif case == "marker ask":
        ask = make_ask(MARK_1, "marker", Q_BRANCH, BRANCHES)
    elif case == "dispatch ask":
        ask = make_ask(DSP_ID, "dispatch", Q_BRANCH, BRANCHES)
        blk = block("integration", tool_use_id="toolu_dsp")
    else:
        ask = make_ask(SEL_ID, "file", Q_BRANCH, BRANCHES)
    assert di.selection_answer(blk, ask, transcript=TRANSCRIPT, at=AT) is None


# ------------------------------------------------ worker-session replies (check C), by records


def says(uuid: str, text: str, minute: int) -> dict:
    return {
        "type": "assistant",
        "uuid": uuid,
        "timestamp": f"2026-12-18T08:{minute:02d}:00Z",
        "message": {"content": [{"type": "text", "text": f"DECISION NEEDED: {text}"}]},
    }


def uses(uuid: str, tool_use_id: str, name: str, tool_input: dict, minute: int) -> dict:
    return {
        "type": "assistant",
        "uuid": uuid,
        "timestamp": f"2026-12-18T08:{minute:02d}:00Z",
        "message": {
            "content": [
                {
                    "type": "tool_use",
                    "id": tool_use_id,
                    "name": name,
                    "input": tool_input,
                }
            ]
        },
    }


def person(uuid: str, text: str, minute: int) -> dict:
    return {
        "type": "user",
        "uuid": uuid,
        "timestamp": f"2026-12-18T08:{minute:02d}:00Z",
        "message": {"role": "user", "content": text},
    }


def returns(uuid: str, tool_use_id: str, content, minute: int, **extra) -> dict:
    return {
        "type": "user",
        "uuid": uuid,
        "timestamp": f"2026-12-18T08:{minute:02d}:00Z",
        "message": {"content": [block(content, tool_use_id, **extra)]},
    }


def settle(records: list[dict], asks: list[dict], session: str = SESSION) -> list[dict]:
    return di.settle_records(
        records, asks, session=session, transcript=TRANSCRIPT, at=AT
    )


ASK_1 = make_ask(MARK_1, "marker", "Approve the plan?")
ASK_2 = make_ask(MARK_2, "marker", "Skip the flaky test?")
DISPATCH = make_ask(DSP_ID, "dispatch", "Use A or B?")
MADE_1 = says("aaaa1111", "Approve the plan?", 1)
MADE_2 = says("bbbb2222", "Skip the flaky test?", 3)


def test_check_c_a_worker_session_reply_never_answers_it_only_flags_the_candidate() -> (
    None
):
    words = "yes, approve it"
    events = settle([MADE_1, person("r1", words, 2)], [ASK_1])
    (flag,) = events
    assert flag["event"] == "flagged" and flag["reason"] == "unverified_source"
    assert (flag["ask_id"], flag["candidates"], flag["words"]) == (
        MARK_1,
        [MARK_1],
        words,
    )
    assert flag["evidence"] == {"record_uuid": "r1", "transcript": TRANSCRIPT}
    assert flag["event_id"] == f"flagged:unverified_source:{MARK_1}:r1"


def test_check_c_even_a_reply_that_names_the_bound_code_with_one_open_ask_only_flags(
    tmp_path: Path,
) -> None:
    text = f"{ASK_1['code']}: approved"
    events = settle([MADE_1, person("r1", text, 2)], [ASK_1])
    assert [(e["event"], e["reason"]) for e in events] == [
        ("flagged", "unverified_source")
    ]
    assert events[0]["words"] == text
    out = stays_open_after(tmp_path, [ASK_1], events)
    assert [r.ask_id for r in out.outstanding] == [MARK_1] and out.resolved == []


def test_check_c_each_candidate_gets_one_flag_that_lists_all_of_them() -> None:
    records = [MADE_1, MADE_2, person("r1", "go with the second one", 4)]
    events = settle(records, [ASK_1, ASK_2])
    assert [(e["ask_id"], e["candidates"]) for e in events] == [
        (MARK_1, [MARK_1, MARK_2]),
        (MARK_2, [MARK_1, MARK_2]),
    ]
    assert {e["reason"] for e in events} == {"unverified_source"}
    assert {e["words"] for e in events} == {"go with the second one"}
    assert len({e["event_id"] for e in events}) == 2
    assert events == settle(
        records, [ASK_1, ASK_2]
    )  # a second pass writes the same ids


def test_the_candidates_are_the_asks_after_the_previous_person_record() -> None:
    records = [
        MADE_1,
        person("r1", "ok, noted", 2),
        MADE_2,
        person("r2", "skip it", 4),
    ]
    events = settle(records, [ASK_1, ASK_2])
    assert [(e["ask_id"], e["evidence"]["record_uuid"]) for e in events] == [
        (MARK_1, "r1"),
        (MARK_2, "r2"),
    ]
    assert events[1]["candidates"] == [MARK_2]


def test_a_dispatch_ask_is_a_candidate_too_and_a_selection_ask_is_not() -> None:
    records = [
        uses(
            "d1",
            "toolu_dsp",
            "Bash",
            {"command": "orca orchestration ask --question 'x'"},
            1,
        ),
        uses("s1", "toolu_sel", "AskUserQuestion", {"questions": []}, 2),
        person("r1", "A", 3),
    ]
    events = settle(records, [DISPATCH, SELECTION])
    assert [(e["ask_id"], e["reason"]) for e in events] == [
        (DSP_ID, "unverified_source")
    ]


def test_a_question_or_a_nudge_is_never_a_candidate_and_does_not_end_the_window() -> (
    None
):
    records = [
        MADE_1,
        person("r1", "which plan do you mean?", 2),
        person("r2", "continue", 3),
        person("r3", "the second plan", 4),
    ]
    events = settle(records, [ASK_1])
    assert [(e["evidence"]["record_uuid"], e["words"]) for e in events] == [
        ("r3", "the second plan")
    ]


def test_a_record_the_machine_marker_constant_refuses_is_flagged_machine_record() -> (
    None
):
    relay_body = (
        "\nYou have 1 orchestration message. Run `orca orchestration check`.\n\n"
    )
    relay_body += (
        "[ASK-RELAY] " + MARK_1 + "\n" + ASK_1["code"] + "\n\nApprove the plan?"
    )
    records = [
        MADE_1,
        person("r1", relay_body, 2),
        person("r2", f"[COORD-TYPED] {ASK_1['code']}: approved", 3),
        person("r3", "approved", 4),
    ]
    events = settle(records, [ASK_1])
    assert [(e["evidence"]["record_uuid"], e["reason"]) for e in events] == [
        ("r1", "machine_record"),
        ("r2", "machine_record"),
        (
            "r3",
            "unverified_source",
        ),  # a machine record does not end the candidate window
    ]
    assert events[0]["words"] == relay_body  # verbatim
    assert all(e["event"] == "flagged" for e in events)


def test_a_reply_that_echoes_the_question_text_is_a_machine_record_for_that_ask() -> (
    None
):
    records = [MADE_1, MADE_2, person("r1", "Approve the plan?\nyes", 4)]
    events = settle(records, [ASK_1, ASK_2])
    assert [(e["ask_id"], e["reason"]) for e in events] == [
        (MARK_1, "machine_record"),
        (MARK_2, "unverified_source"),
    ]


def test_matching_never_crosses_sessions() -> None:
    other = make_ask("ask1:99999999:rec:aaaa1111#0", "marker", "Approve the plan?")
    records = [MADE_1, person("r1", "yes", 2)]
    assert (
        settle(records, [other]) == []
    )  # the asks of another session are not this one's
    events = settle(records, [other, ASK_1])
    assert [e["ask_id"] for e in events] == [MARK_1]
    assert events[0]["candidates"] == [MARK_1]


def test_an_ask_older_than_the_records_read_is_a_candidate_until_a_person_speaks() -> (
    None
):
    records = [person("r1", "ok", 2), MADE_2, person("r2", "skip", 4)]
    events = settle(records, [ASK_1, ASK_2])  # ASK_1's own record is not among them
    assert [(e["ask_id"], e["evidence"]["record_uuid"]) for e in events] == [
        (MARK_1, "r1"),
        (MARK_2, "r2"),
    ]


@pytest.mark.stand_in
def test_a_selection_result_in_a_session_pass_closes_with_the_record_time_only_when_valid(
    tmp_path: Path,
) -> None:
    made = uses("s1", "toolu_sel", "AskUserQuestion", {"questions": []}, 1)
    good = returns("u1", "toolu_sel", pairs((Q_BRANCH, "master")), 2)
    (event,) = settle([made, good], [SELECTION])
    assert (event["event"], event["answer"], event["evidence_at"]) == (
        "answered",
        "master",
        "2026-12-18T08:02:00Z",
    )
    bad = returns("u1", "toolu_sel", "boom", 2, is_error=True)
    (event,) = settle([made, bad], [SELECTION])
    assert (event["event"], event["reason"]) == ("flagged", "selection_not_answered")
    out = stays_open_after(tmp_path, [SELECTION], [event])
    assert [r.ask_id for r in out.outstanding] == [SEL_ID]
    unlisted = returns("u1", "toolu_sel", pairs((Q_BRANCH, "elsewhere")), 2)
    assert [e["reason"] for e in settle([made, unlisted], [SELECTION])] == [
        "selection_not_answered"
    ]


@pytest.mark.stand_in
def test_a_stand_in_dispatch_or_marker_ask_ignores_a_tool_result_with_a_listed_label() -> (
    None
):
    made = uses(
        "d1",
        "toolu_dsp",
        "Bash",
        {"command": "orca orchestration ask --question 'x'"},
        1,
    )
    dispatch = make_ask(DSP_ID, "dispatch", Q_BRANCH, BRANCHES)
    reply = returns("u1", "toolu_dsp", "integration", 2)
    assert settle([made, reply], [dispatch]) == []
    assert settle([MADE_1, returns("u2", "toolu_x", "approved", 2)], [ASK_1]) == []


# ------------------------------------------- the stand-in guard itself (it can fail and can pass)


def test_an_unmarked_test_cannot_build_a_successful_result() -> None:
    with pytest.raises(AssertionError, match="stand_in"):
        block("integration")
    assert block("boom", is_error=True)["is_error"] is True  # an error needs no mark


@pytest.mark.stand_in
def test_a_marked_test_can_build_a_successful_result() -> None:
    assert block("integration")["content"] == "integration"


# ============================= Task 20: `asks answer`, the owner's chat words (checks L, K, G, B)
#
# The real command, the real fold and real files under ``tmp_path``; only the git reads are a canned
# ``FakeGit``, the working folder is the Coordinator checkout, and the clock is fixed. The
# transcripts are STAND-INS: built here with the fields read from a live Claude Code record
# (``cwd``, ``sessionId``, ``uuid``, ``timestamp``, ``type``, ``message``, ``parentUuid``,
# ``isSidechain``, ``gitBranch``), never read from ``~/.claude/projects``. No test here builds a
# tool result, so none carries ``stand_in``.

NOW = datetime(2026, 12, 18, 10, 0, 0, tzinfo=timezone.utc)
COORD_SESSION = "0b7e3a91-5c2d-4f8e-9a1b-2c3d4e5f6a7b"
OWNER_TIME = "2026-12-18T09:30:00Z"
COORD_BY = (
    "coordinator:COORD-IronClaude"  # the repo name of the canned origin (FakeGit)
)


def ask_id(n: int) -> str:
    return ID_A if n == 1 else f"ask1:6f1c2d40:rec:{n:08d}#0"


def real_ask(
    n: int, question: str | None = None, options=None, kind: str = "marker", **over
) -> dict:
    """An ``asked`` event whose saved ``payload_hash`` really is the hash of its question."""
    question = question or f"Question {n}?"
    options = options or []
    fields = {
        "kind": kind,
        "question": question,
        "options": options,
        "payload_hash": payload_hash(
            {"kind": kind, "question": question, "options": options}
        ),
        **over,
    }
    return ask_event(n, **fields)


class AnswerWorld:
    """A main checkout, the Coordinator checkout, two registered worktrees and a transcript folder."""

    def __init__(self, tmp_path: Path, monkeypatch) -> None:
        self.monkeypatch = monkeypatch
        self.base = tmp_path / "repo"
        self.main = self.base / "main"
        self.coord = self.base / "Coordinator"
        self.wt = self.base / "issue-989"
        self.wt2 = self.base / "issue-7"
        self.projects = tmp_path / "projects"
        for folder in (self.main, self.coord, self.wt, self.wt2, self.projects):
            folder.mkdir(parents=True)
            assert (
                tmp_path.resolve() in folder.resolve().parents
            )  # M-7: temporary roots
        self.git = FakeGit(
            porcelain(
                (self.main, "master"),
                (self.coord, "Coordinator"),
                (self.wt, "ironbelly/issue-989"),
                (self.wt2, "ironbelly/issue-7"),
            )
        )
        monkeypatch.setattr(ds, "default_git_runner", self.git)
        monkeypatch.setattr(dc, "utc_now", lambda: NOW)
        monkeypatch.chdir(self.coord)
        self.coord_source.parent.mkdir(parents=True)
        self.coord_source.touch()  # Coordinator.jsonl exists; a test of its absence removes it

    @property
    def coord_source(self) -> Path:
        return self.coord / ".dev" / "decisions" / "Coordinator.jsonl"

    @property
    def source(self) -> Path:
        return self.wt / ".dev" / "decisions" / "issue-989.jsonl"

    def write_asks(self, *events: dict, root: Path | None = None) -> Path:
        base = (root or self.wt) / ".dev" / "decisions"
        name = (
            "Coordinator.jsonl"
            if root == self.coord
            else f"{(root or self.wt).name}.jsonl"
        )
        return write_source(base, name, list(events))

    def owner(self, uuid: str, text: str, *, cwd=None, session=COORD_SESSION) -> dict:
        return {
            "type": "user",
            "uuid": uuid,
            "timestamp": OWNER_TIME,
            "cwd": str(cwd or self.coord),
            "sessionId": session,
            "parentUuid": None,
            "isSidechain": False,
            "gitBranch": "Coordinator",
            "message": {"role": "user", "content": text},
        }

    def assistant(self, uuid: str = "asst-0", *, cwd=None, session=COORD_SESSION):
        return {
            "type": "assistant",
            "uuid": uuid,
            "timestamp": "2026-12-18T09:29:00Z",
            "cwd": str(cwd or self.coord),
            "sessionId": session,
            "message": {"content": [{"type": "text", "text": "Which one?"}]},
        }

    def transcript(self, *records: dict, session: str = COORD_SESSION) -> Path:
        path = self.projects / "folder" / f"{session}.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records),
            encoding="utf-8",
        )
        return path

    def run(self, target: str, path: Path, uuid: str, *flags: str, channel="chat"):
        argv = ["answer", target, "--channel", channel]
        argv += ["--transcript", str(path), "--record", uuid, *flags]
        return CliRunner().invoke(asks_group, argv)

    def say(self, target: str, text: str, uuid: str = "rec-1", *flags: str):
        """The owner's ``text`` typed in the coordinator's chat, then ``asks answer`` run on it."""
        path = self.transcript(self.assistant(), self.owner(uuid, text))
        result = self.run(target, path, uuid, *flags)
        return result.exit_code, json.loads(result.output)

    def lines(self) -> list[dict]:
        text = self.coord_source.read_text(encoding="utf-8")
        return [json.loads(line) for line in text.splitlines()]

    def folded(self):
        return fold(
            [
                ("issue-989.jsonl", read_source(self.source)),
                ("Coordinator.jsonl", read_source(self.coord_source)),
            ]
        )


@pytest.fixture
def world(tmp_path: Path, monkeypatch) -> AnswerWorld:
    return AnswerWorld(tmp_path, monkeypatch)


def status_of(world: AnswerWorld) -> dict[str, str]:
    return {row.ask_id: row.status for row in world.folded().rows}


def test_check_l_a_bound_code_closes_exactly_its_own_ask_with_the_verbatim_span(world):
    world.write_asks(real_ask(1), real_ask(2))
    text = "q-000001: main, then retest \u2014 \u00fcber ok\nsecond line"
    code, out = world.say("q-000001", text)
    assert (code, out["status"], out["match"], out["by"]) == (
        0,
        "applied",
        "bound_code",
        COORD_BY,
    )
    (line,) = world.lines()
    assert line["event"] == "answered" and line["ask_id"] == ask_id(1)
    assert line["answer"] == "main, then retest \u2014 \u00fcber ok\nsecond line"
    assert (line["channel"], line["match"]) == ("chat", "bound_code")
    assert status_of(world) == {ask_id(1): "answered", ask_id(2): "open"}


def test_an_ask_id_argument_closes_the_ask_whose_code_the_record_binds(world):
    world.write_asks(real_ask(1), real_ask(2))
    code, out = world.say(ask_id(2), "q-000002: skip it")
    assert (code, out["match"]) == (0, "bound_code")
    assert status_of(world) == {ask_id(1): "open", ask_id(2): "answered"}


def test_codes_listed_together_close_only_the_named_ask_and_carry_shared_span(world):
    world.write_asks(real_ask(1), real_ask(2))
    code, _ = world.say("q-000001", "q-000001 and q-000002: approved")
    (line,) = world.lines()
    assert code == 0 and line["answer"] == "approved" and line["shared_span"] is True
    assert status_of(world) == {ask_id(1): "answered", ask_id(2): "open"}


def test_a_record_naming_no_code_closes_the_only_open_entry_as_named_by_cli(world):
    world.write_asks(real_ask(1))
    text = "go ahead with master "
    code, out = world.say("q-000001", text)
    (line,) = world.lines()
    assert (code, out["match"], line["match"]) == (0, "named_by_cli", "named_by_cli")
    assert line["answer"] == text  # the whole record, verbatim
    assert status_of(world) == {ask_id(1): "answered"}


def test_check_l_a_record_naming_no_code_while_two_are_open_is_ambiguous_and_writes_nothing(
    world,
):
    world.write_asks(real_ask(1), real_ask(2))
    code, out = world.say("q-000001", "go ahead with master")
    assert (code, out["status"], out["reason"]) == (2, "refused", "ambiguous")
    assert world.coord_source.read_bytes() == b""
    assert status_of(world) == {ask_id(1): "open", ask_id(2): "open"}


def test_a_bound_code_that_is_not_the_argument_is_a_pointer_mismatch(world):
    world.write_asks(real_ask(1), real_ask(2))
    code, out = world.say("q-000001", "q-000002: yes")
    assert (code, out["reason"]) == (2, "pointer_mismatch")
    assert world.coord_source.read_bytes() == b""


def test_a_bound_code_of_a_closed_ask_is_still_not_the_argument(world):
    world.write_asks(real_ask(1), real_ask(2))
    world.write_asks(
        close_event("answered", ask_id(2), "rec-old", by=COORD_BY), root=world.coord
    )
    before = world.coord_source.read_bytes()
    code, out = world.say("q-000001", "q-000002: yes")
    assert (code, out["reason"]) == (2, "pointer_mismatch")
    assert world.coord_source.read_bytes() == before


def test_a_code_named_only_as_a_mention_is_an_unbound_code(world):
    world.write_asks(real_ask(1))
    code, out = world.say("q-000001", "about q-000001 I agree with the plan")
    assert (code, out["reason"]) == (2, "unbound_code")
    assert world.coord_source.read_bytes() == b""


@pytest.mark.parametrize(
    "text",
    [
        "[ASK-RELAY] q-000001: approved",
        "<system-reminder>q-000001: approved</system-reminder>",
        "You have 3 orchestration messages. Run `orca orchestration check`",
        "see the relay below\n[SWEEP-CHANGE] q-000001: approved",
        "Question 1? approved",  # the stored question text, outside a bound span
        "continue",  # a nudge is not the owner's answer
    ],
)
def test_a_machine_record_is_refused_and_writes_nothing(world, text):
    world.write_asks(real_ask(1))
    code, out = world.say("q-000001", text)
    assert (code, out["reason"]) == (2, "machine_record")
    assert world.coord_source.read_bytes() == b""
    assert status_of(world) == {ask_id(1): "open"}


def test_a_context_request_closes_nothing_and_flags_the_owner_s_words(world):
    world.write_asks(real_ask(1))
    code, out = world.say("q-000001", "q-000001: which branch do you mean?")
    assert (code, out["reason"]) == (2, "context_request")
    (flag,) = world.lines()
    assert (flag["event"], flag["reason"], flag["ask_id"]) == (
        "flagged",
        "context_request",
        ask_id(1),
    )
    assert flag["words"] == "which branch do you mean?"
    assert flag["evidence"]["record_uuid"] == "rec-1"
    assert status_of(world) == {ask_id(1): "open"}
    again, _ = world.say("q-000001", "q-000001: which branch do you mean?")
    assert again == 2 and len(world.lines()) == 1  # the flag is written once


def test_a_no_code_question_is_a_context_request_too(world):
    world.write_asks(real_ask(1))
    code, out = world.say("q-000001", "what are my options?")
    assert (code, out["reason"]) == (2, "context_request")
    assert [e["reason"] for e in world.lines()] == ["context_request"]
    assert status_of(world) == {ask_id(1): "open"}


def test_a_stale_saved_hash_is_a_hash_mismatch_flag_and_no_closing(world):
    world.write_asks(real_ask(1, payload_hash="b" * 64))
    code, out = world.say("q-000001", "q-000001: approved")
    assert (code, out["reason"]) == (2, "hash_mismatch")
    (flag,) = world.lines()
    assert (flag["event"], flag["reason"], flag["words"]) == (
        "flagged",
        "hash_mismatch",
        "approved",
    )
    assert flag["evidence"]["record_uuid"] == "rec-1"
    assert status_of(world) == {ask_id(1): "open"}


def test_an_ask_with_a_missing_options_key_in_its_hash_is_not_a_mismatch(world):
    stale = payload_hash({"kind": "marker", "question": "Question 1?", "options": None})
    world.write_asks(real_ask(1, payload_hash=stale))
    code, _ = world.say("q-000001", "q-000001: approved")
    assert code == 0 and status_of(world) == {ask_id(1): "answered"}


def test_an_unknown_code_is_unmatched_and_writes_nothing(world):
    world.write_asks(real_ask(1))
    code, out = world.say("q-ffffff", "q-ffffff: yes")
    assert (code, out["reason"]) == (2, "unmatched")
    assert world.coord_source.read_bytes() == b""


def test_a_code_held_by_two_open_asks_is_ambiguous_code(world):
    world.write_asks(real_ask(1), real_ask(2, code="q-000001"))
    code, out = world.say("q-000001", "q-000001: yes")
    assert (code, out["reason"]) == (2, "ambiguous_code")
    code, out = world.say(
        ask_id(1), "q-000001: yes"
    )  # the ask id names one, the code two
    assert (code, out["reason"]) == (2, "ambiguous_code")
    assert world.coord_source.read_bytes() == b""


def test_the_same_event_id_with_another_body_is_an_event_conflict(world):
    world.write_asks(real_ask(1))
    held = close_event("answered", ask_id(1), "rec-1", answer="other", by=COORD_BY)
    world.write_asks(held, root=world.coord)
    code, out = world.say("q-000001", "q-000001: approved")
    assert (code, out["reason"]) == (2, "event_conflict")
    assert [e["event"] for e in world.lines()] == ["answered", "flagged"]
    assert world.lines()[0]["answer"] == "other"


def test_an_answer_over_the_event_limit_is_oversized_and_never_truncated(world):
    world.write_asks(real_ask(1))
    code, out = world.say("q-000001", "q-000001: " + "x" * 300_000)
    assert (code, out["reason"]) == (2, "oversized")
    assert world.coord_source.read_bytes() == b""


def test_the_same_record_again_is_a_duplicate_and_adds_no_line(world):
    world.write_asks(real_ask(1), real_ask(2))
    first = world.say("q-000001", "q-000001: approved")
    held = world.coord_source.read_bytes()
    again = world.say("q-000001", "q-000001: approved")
    assert (first[0], first[1]["status"]) == (0, "applied")
    assert (again[0], again[1]["status"]) == (0, "duplicate")
    assert world.coord_source.read_bytes() == held
    # a no-code record closes the one entry left open; its retry is a duplicate too, although the
    # entry is no longer open and so no longer "the only open entry"
    other = world.say("q-000002", "approved by me", "rec-2")
    assert (other[0], other[1]["match"]) == (0, "named_by_cli")
    held = world.coord_source.read_bytes()
    retry = world.say("q-000002", "approved by me", "rec-2")
    assert (retry[0], retry[1]["status"]) == (0, "duplicate")
    assert world.coord_source.read_bytes() == held
    # a different no-code record for the closed entry is refused: nothing is open, so the named
    # entry is not the only open entry (requirements 7.5: ``ambiguous``, never ``unmatched``)
    late = world.say("q-000002", "no, the other one", "rec-3")
    assert (late[0], late[1]["reason"]) == (2, "ambiguous")
    assert world.coord_source.read_bytes() == held


def test_a_no_code_record_naming_a_closed_ask_while_another_is_open_is_ambiguous(world):
    world.write_asks(real_ask(1), real_ask(2))
    assert (
        world.say("q-000001", "q-000001: approved", "rec-1")[0] == 0
    )  # ask 1 is closed
    held = world.coord_source.read_bytes()
    # ask 2 is still open and the record names no code: the named (closed) ask is not the only
    # open entry, so the command refuses with ``ambiguous`` and writes nothing
    code, out = world.say("q-000001", "no code in this one", "rec-2")
    assert (code, out["reason"]) == (2, "ambiguous")
    assert world.coord_source.read_bytes() == held
