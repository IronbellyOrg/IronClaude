"""Matching an owner's words to an open ask (issue 989): machine markers, bound codes, codes.

Acceptance check L of the requirements (section 14.3) and the machine-record half of check K.
The end of the file holds Task 10: the selection-answer path (check M, on a STAND-IN result
shape: the tests marked ``@pytest.mark.stand_in``, see the note there) and the worker-session
flags (check C).
"""

from __future__ import annotations

import dataclasses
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
from superclaude.cli.asks.decision_fold import Row, fold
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


def test_a_pasted_or_merged_coordinator_line_is_refused() -> None:
    def pasted(body: str) -> str:
        return f'\n\n<pasted_content id="9618">\n{body}\n</pasted_content id="9618">\n'

    line = "[coordinator] For your question q-ab12cd: Pick: yes"
    quoted_opening = f"you sent `{line}` but I want the other one"
    own_words_then_paste = "my half typed words " + pasted(line)
    merged = "half typed " + line
    for text in (
        pasted("[coordinator] go on"),
        merged,
        quoted_opening,
        own_words_then_paste,
    ):
        assert refuse_machine_record(text, ASK_A) == "machine_record", text
    for text in (pasted("main"), pasted("[coordinator] go on") + "my own words"):
        assert refuse_machine_record(text, ASK_A) is None, text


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
    assert (out["detail"], out.get("candidates")) == ("no_relay_evidence", [])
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
    assert (late[1]["detail"], late[1].get("candidates")) == ("not_open", [])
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
    assert (out["detail"], out.get("candidates")) == ("not_open", [])
    assert world.coord_source.read_bytes() == held


# ------------------------------------------------ relay fit rule (issue 1628, rules R2 to R8)
#
# The pure half of the plain-reply rule: which labels an ask offers, whether the owner's words fit
# an ask, and what ``relay_target`` decides over the asks a coordinator relayed. The two stored
# questions below are the real ones (q-8f5f00, q-be8830 of the live ledger), which the old
# whole-ledger gate refused as ``ambiguous``.

Q_LAUNCHER = (
    'Does the "freeze the scorers before scoring" rule also cover the launcher, the program that '
    "starts the scorer? Category: owner-only Context: Pull request 1621 holds one unresolved "
    "review comment: the Decide test harness scores from an unhashed case folder instead of the "
    "frozen one. The fix changes only the launcher, so no frozen scorer file changes. Options: "
    "- Launcher is outside the freeze: the worker fixes the launcher, the scorer then reads the "
    "frozen case folder, and the finished study (owner30-s4) stays valid with no paid rerun. "
    "- Launcher counts as part of the scorer: nothing changes for scoring now; the launcher "
    "refuses the unfrozen folder (about 8 lines), and any later fix needs a fresh freeze and a "
    "rerun. Recommend: Launcher is outside the freeze (Agent triage): no frozen file changes, "
    "and the fix makes scoring read the frozen cases, which makes the freeze stronger. Evidence: "
    "/home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/issues/917/brainstorm-case-dir/"
    "recommendation.md"
)
Q_PRIORITY = (
    "May I move the `## Priority` block to the top of the two release-testing body templates, "
    "outside the plan's file list? Category: open-decision Context: Tasks 5 and 6 moved "
    "`## Priority` to the top of the four create templates. Seven pinned tests then fail, because "
    "`parent-body.md` and `test-body.md` must keep the create template's headings in the same "
    "order. The plan's Constraints say these two files are not touched, so editing them needs "
    "your yes. Options: - Move the block in both templates: I move the existing `## Priority` "
    "heading and its one line to the top of each of the two files, like the create templates. "
    "The seven tests pass. Part A then stays one PR with 2 more files, and the PR notes name "
    "them. - Leave them alone: the seven tests stay red, so Part A cannot merge as it is. "
    "Someone must fix them in another change first. Recommend: Move the block in both templates "
    "(Agent triage): it is the smallest edit that keeps a rule the repository already pins. "
    "Evidence: `/home/coder/workspaces/worktrees/IronClaude/issue-1301/tests/skills/"
    "test_release_testing_coverage.py` (line 385, `body_heading_problems`)"
)
OWNER_LAUNCHER = "Decision : launcher is outside the freeze for now yes"
OWNER_PRIORITY = "1301: Yes, move the priority block to the top"


def rt_ask(
    n: int, question: str, *, options=None, code="auto", open_: bool = True
) -> dict:
    """A fold-row-shaped ask for ``relay_target``: ``open`` says whether the named row is open."""
    return {
        "ask_id": f"ask1:test:rec:{n:04d}#0",
        "code": f"q-{n:06x}" if code == "auto" else code,
        "question": question,
        "options": options if options is not None else [],
        "open": open_,
    }


def relayed(*asks: dict) -> list[dict]:
    """The candidates of a relay window: each ask with the uuid of the record that relayed it."""
    return [{**ask, "relay_uuid": f"relay-{i}"} for i, ask in enumerate(asks, 1)]


SHIP = rt_ask(
    1,
    "Which launcher do we ship? Options: - Ship the launcher: now. - Hold the launcher: later. "
    "Recommend: Ship the launcher.",
)
MOVE = rt_ask(
    2,
    "Move the block? Options: - Move the block in both templates: yes. - Leave them alone: no. "
    "Evidence: /x/issue-1301/y",
)
THIRD = rt_ask(3, "Third? Options: - Alpha path here: a - Beta path here: b")


def decide(words: str, named: dict, *asks: dict, shown: bool = False):
    return dm.relay_target(words, named, relayed(*asks), shown_verbatim=shown)


def test_the_label_parser_reads_the_flattened_question_of_q_8f5f00() -> None:
    assert dm.parse_option_labels(Q_LAUNCHER) == [
        "Launcher is outside the freeze",
        "Launcher counts as part of the scorer",
    ]
    assert dm.parse_option_labels(Q_PRIORITY) == [
        "Move the block in both templates",
        "Leave them alone",
    ]


def test_the_label_parser_gives_no_label_without_an_options_block_or_without_a_colon() -> (
    None
):
    assert dm.parse_option_labels("Which branch should the fix go to?") == []
    assert dm.parse_option_labels("") == []
    # a piece with no ": " yields no label and is skipped; the next piece still does
    text = "Q? Options: - A plain sentence with no colon - Real label here: yes. Recommend: x"
    assert dm.parse_option_labels(text) == ["Real label here"]
    # the block ends at Evidence: when there is no Recommend:, and at the end of the question
    assert dm.parse_option_labels(
        "Q? Options: - Keep it: ok. Evidence: - Other: no"
    ) == ["Keep it"]
    assert dm.parse_option_labels("Q? Options: - Keep it: ok. - Drop it: no") == [
        "Keep it",
        "Drop it",
    ]


def test_the_label_parser_drops_short_labels_and_affirmation_words() -> None:
    text = "Q? Options: - Yes: do it. - No: stop. - Go: now. - Approved: fine. - Ship it: now."
    assert dm.parse_option_labels(text) == ["Ship it"]


def test_a_non_empty_options_list_is_the_label_source_and_the_parser_is_not_used() -> (
    None
):
    """Mutant: ignore ``options`` and parse the question text only (this test then fails)."""
    ask = rt_ask(
        9, "Ship it? No options block here.", options=[{"label": "Ship the launcher"}]
    )
    assert dm.ask_labels(ask) == ["Ship the launcher"]
    assert dm.words_fit("ok, ship the launcher.", ask) is True
    assert dm.words_fit("hold the launcher", ask) is False
    # plain strings are labels too, as ``decision_ingest._labels`` reads them
    assert dm.ask_labels(rt_ask(9, "Q?", options=["Ship the launcher"])) == [
        "Ship the launcher"
    ]
    # with a non-empty list the question's own Options block is not read
    both = rt_ask(
        9, "Q? Options: - From the text: x", options=[{"label": "From the list"}]
    )
    assert dm.ask_labels(both) == ["From the list"]
    # an empty list falls back to the parser
    assert dm.ask_labels(rt_ask(9, "Q? Options: - From the text: x", options=[])) == [
        "From the text"
    ]


def test_a_label_only_in_a_competitors_options_list_and_a_reply_fitting_both_is_several_fit() -> (
    None
):
    one = rt_ask(1, "First?", options=[{"label": "Ship the launcher"}])
    two = rt_ask(2, "Second?", options=[{"label": "Hold the release"}])
    result = decide("ship the launcher and hold the release", one, one, two)
    assert (result.accepted, result.detail) == (False, "several_fit")
    assert [c["fits"] for c in result.candidates] == [True, True]


@pytest.mark.parametrize(
    ("words", "question", "fit"),
    [
        (OWNER_PRIORITY, Q_PRIORITY, True),  # 1301 only inside .../issue-1301/tests/...
        ("see 1301.", "x issue-1301/y", True),  # punctuation is not a word character
        (
            "1301",
            "see abc_1301 only",
            False,
        ),  # an underscore counts as a word character
        ("abc_1301", "issue-1301/tests", False),
        ("\uff11\uff13\uff10\uff11", "issue-1301/tests", False),  # full-width digits
        ("1301", "\uff11\uff13\uff10\uff11 and issue-1301x", False),
        ("1301", "payload sha256=3f91301a77e0 here", False),  # digits inside a hash
        ("42", "item 42 and issue-1301/y", False),  # needs 3 or more digits
        ("1301", "issue-13010/y", False),  # a longer run is another number
    ],
)
def test_the_number_test_is_a_whole_token_of_three_or_more_ascii_digits(
    words: str, question: str, fit: bool
) -> None:
    """Mutant: split the question on whitespace, or accept 2-digit numbers or substrings."""
    assert dm.words_fit(words, rt_ask(1, question)) is fit


def test_the_owner_words_of_both_live_exchanges_fit_only_their_own_ask() -> None:
    launcher, priority = rt_ask(10, Q_LAUNCHER), rt_ask(11, Q_PRIORITY)
    assert dm.words_fit(OWNER_LAUNCHER, launcher) is True  # the label, whole phrase
    assert dm.words_fit(OWNER_LAUNCHER, priority) is False
    assert dm.words_fit(OWNER_PRIORITY, priority) is True  # the number 1301
    assert dm.words_fit(OWNER_PRIORITY, launcher) is False
    assert (
        dm.words_fit("launcher is outside", launcher) is False
    )  # a part of a label is no fit


def test_relay_target_accepts_only_when_the_named_ask_fits_and_no_other_candidate_does() -> (
    None
):
    result = decide("ship the launcher please", SHIP, SHIP, MOVE, THIRD)
    assert (result.accepted, result.detail) == (True, None)
    assert [c["fits"] for c in result.candidates] == [True, False, False]


def test_relay_target_refuses_several_fit_even_with_an_explicit_target() -> None:
    """Mutant: ``fit`` always true for the named ask, or the competitor check removed."""
    words = "ship the launcher and move the block in both templates"
    result = decide(words, SHIP, SHIP, MOVE)
    assert (result.accepted, result.detail) == (False, "several_fit")
    assert [c["fits"] for c in result.candidates] == [True, True]


def test_a_closed_competitor_still_counts_because_competitors_are_status_agnostic() -> (
    None
):
    """Mutant: competitors filtered by outstanding (a closed relayed ask would be skipped)."""
    closed = {**MOVE, "open": False}
    words = "ship the launcher and move the block in both templates"
    result = decide(words, SHIP, SHIP, closed)
    assert (result.accepted, result.detail) == (False, "several_fit")


def test_a_competitor_without_a_code_still_counts() -> None:
    """Mutant: competitors filtered by code (only the named ask needs a code)."""
    codeless = rt_ask(2, MOVE["question"], code=None)
    words = "ship the launcher and move the block in both templates"
    assert decide(words, SHIP, SHIP, codeless).detail == "several_fit"


def test_relay_target_refuses_target_not_fit_when_only_another_candidate_fits() -> None:
    result = decide("move the block in both templates", SHIP, SHIP, MOVE)
    assert (result.accepted, result.detail) == (False, "target_not_fit")
    assert [c["fits"] for c in result.candidates] == [False, True]


def test_relay_target_refuses_no_fit_when_no_candidate_fits() -> None:
    result = decide("something else entirely", SHIP, SHIP, MOVE, THIRD)
    assert (result.accepted, result.detail) == (False, "no_fit")
    assert [c["fits"] for c in result.candidates] == [False, False, False]


def test_relay_target_refuses_not_open_for_a_closed_or_codeless_named_ask() -> None:
    assert (
        decide("ship the launcher", {**SHIP, "open": False}, SHIP).detail == "not_open"
    )
    assert (
        decide("ship the launcher", {**SHIP, "code": None}, SHIP).detail == "not_open"
    )


def test_the_explicit_target_is_never_evidence_by_itself() -> None:
    """REQ-1628004. Mutant: treat the named ask as a candidate when it is not in the window."""
    result = decide("ship the launcher", SHIP, MOVE, THIRD)
    assert (result.accepted, result.detail) == (False, "no_relay_evidence")
    assert [c["ask_id"] for c in result.candidates] == [MOVE["ask_id"], THIRD["ask_id"]]
    assert (
        decide("ship the launcher", SHIP).detail == "no_relay_evidence"
    )  # no candidates


@pytest.mark.parametrize(
    "words", ["yes", "Yes.", "ok", "sure!", "approved", "no", "Yes, approved"]
)
def test_a_bare_affirmation_is_accepted_only_for_the_one_candidate_shown_verbatim(
    words: str,
) -> None:
    only = decide(words, SHIP, SHIP, shown=True)
    assert (only.accepted, only.detail) == (True, None)
    unseen = decide(words, SHIP, SHIP, shown=False)
    assert (unseen.accepted, unseen.detail) == (False, "affirmation_unseen")
    two = decide(words, SHIP, SHIP, MOVE, shown=True)
    assert (two.accepted, two.detail) == (False, "affirmation_unseen")


def test_words_that_only_start_with_an_affirmation_are_not_bare() -> None:
    result = decide("yes but not now", SHIP, SHIP, shown=True)
    assert (result.accepted, result.detail) == (False, "no_fit")


def test_each_candidate_entry_has_exactly_the_five_keys_and_a_question_of_at_most_80() -> (
    None
):
    result = decide("something else entirely", SHIP, SHIP, MOVE)
    for entry, ask in zip(result.candidates, (SHIP, MOVE)):
        assert set(entry) == {"ask_id", "code", "question", "fits", "relay_uuid"}
        assert entry["ask_id"] == ask["ask_id"] and entry["code"] == ask["code"]
        assert (
            entry["question"] == ask["question"][:80] and len(entry["question"]) <= 80
        )
    assert [c["relay_uuid"] for c in result.candidates] == ["relay-1", "relay-2"]


def test_task_notification_is_a_machine_prefix_but_not_a_sweep_prefix() -> None:
    assert "<task-notification>" in dm.MACHINE_PREFIXES
    assert (
        "<task-notification>" not in detector.MACHINE_PREFIXES
    )  # the sweep tuple is unchanged
    text = "<task-notification><task-id>b1</task-id></task-notification>"
    assert dm.refuse_machine_record(text) == "machine_record"
    assert dm.refuse_machine_record("  \n" + text, ASK_A) == "machine_record"
    assert (
        dm.refuse_machine_record("a task notification is fine in words", ASK_A) is None
    )


def test_decision_match_keeps_its_base_import_set_so_it_stays_pure() -> None:
    """Mutant: add ``import os`` (or any file, clock or Orca import) to decision_match.py."""
    import ast

    tree = ast.parse(Path(dm.__file__).read_text(encoding="utf-8"))
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported |= {a.name for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            imported.add(node.module or "")
    assert imported == {
        "__future__",
        "hashlib",
        "re",
        "dataclasses",
        "typing",
        "superclaude.cli.sweep.asks",
    }


# ------------------------------------------ relay window reader (issue 1628, ``_relays_before``)
#
# Every transcript here is written COMPACT (``separators=(",", ":")``), as the host writes its
# own, because the reader's byte filter looks for ``"type":"user"`` and friends.


class Tx:
    """Builds compact records of the coordinator's own session and writes them as its transcript."""

    def __init__(self, world: AnswerWorld) -> None:
        self.world = world
        self.count = 0

    def uid(self, prefix: str) -> str:
        self.count += 1
        return f"{prefix}-{self.count:05d}"

    def rec(self, kind: str, message: dict, uuid: str | None = None, **extra) -> dict:
        return {
            "type": kind,
            "uuid": uuid or self.uid(kind),
            "timestamp": OWNER_TIME,
            "cwd": str(self.world.coord),
            "sessionId": COORD_SESSION,
            "parentUuid": None,
            "isSidechain": False,
            "message": message,
            **extra,
        }

    def person(self, text: str, uuid: str | None = None) -> dict:
        return self.rec("user", {"role": "user", "content": text}, uuid)

    def notice(self) -> dict:
        text = "\nYou have 3 orchestration messages. Run `orca orchestration check --run run_1`."
        return self.person(text)

    def task_notice(self) -> dict:
        return self.person(
            "<task-notification><task-id>b1</task-id></task-notification>"
        )

    def summary(self, uuid: str | None = None) -> dict:
        text = "This session is being continued from a previous conversation that ran out of context."
        return self.rec(
            "user", {"role": "user", "content": text}, uuid, isCompactSummary=True
        )

    def result(self, text: str, form: str = "string", uuid: str | None = None) -> dict:
        content = text if form == "string" else [{"type": "text", "text": text}]
        block = {"type": "tool_result", "tool_use_id": "toolu_1", "content": content}
        return self.rec("user", {"role": "user", "content": [block]}, uuid)

    def says(self, text: str, uuid: str | None = None) -> dict:
        return self.rec(
            "assistant", {"content": [{"type": "text", "text": text}]}, uuid
        )

    def tool_use(self, tool_input: dict | None = None, uuid: str | None = None) -> dict:
        block = {
            "type": "tool_use",
            "id": "toolu_2",
            "name": "Bash",
            "input": tool_input or {},
        }
        return self.rec("assistant", {"content": [block]}, uuid)

    def thinking(self, text: str) -> dict:
        return self.rec(
            "assistant", {"content": [{"type": "thinking", "thinking": text}]}
        )

    def filler(self) -> dict:
        return self.tool_use({"command": "true"})

    def sidechain(self, record: dict) -> dict:
        return {**record, "isSidechain": True}

    def other_session(self, record: dict) -> dict:
        return {**record, "sessionId": "ffffffff-0000-4000-8000-000000000000"}

    def write(self, *records: dict) -> Path:
        path = self.world.projects / "folder" / f"{COORD_SESSION}.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            "".join(
                json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n"
                for r in records
            ),
            encoding="utf-8",
        )
        return path


def relay_msg(n: int, question: str | None = None, code: str | None = "auto") -> str:
    """One relay message as the host packs it: a subject line, then the relay body (relay.py)."""
    row = {
        "ask_id": ask_id(n),
        "kind": "marker",
        "row_id": f"r{n}",
        "first_seen": "2026-12-22T10:00:00Z",
        "question": question or f"Question {n}?",
    }
    shown_code = f"q-{n:06x}" if code == "auto" else code
    return f"msg_{n} from=ask-relay subj=Ask relay\n{format_body(row, shown_code)}"


def window_of(
    world: AnswerWorld, records: list[dict], owner_uuid: str = "owner-1", extra=()
):
    """Write ``records`` as the transcript and read the relay window before ``owner_uuid``.

    ``extra`` rows join the folded ones: an ``asked`` event always carries a code, so a row with no
    code (no ``asked`` line in any source) is built by hand.
    """
    rows = {r.ask_id: r for r in world.folded().rows}
    rows.update({r.ask_id: r for r in extra})
    path = Tx(world).write(*records)
    return dc._relays_before(path, owner_uuid, COORD_SESSION, rows)


def ids_of(window) -> list[str]:
    return [c["ask_id"] for c in window.candidates]


def reader_world(world: AnswerWorld, count: int = 3) -> tuple[AnswerWorld, Tx]:
    world.write_asks(*[real_ask(n) for n in range(1, count + 1)])
    return world, Tx(world)


def test_a_window_of_222_filler_records_after_a_summary_boundary_yields_the_relay(
    world,
):
    world, tx = reader_world(world)
    summary = tx.summary("summary-1")
    records = [
        tx.person("earlier talk"),
        summary,
        tx.result(relay_msg(1)),
        *[tx.filler() for _ in range(222)],
        tx.person("the reply", "owner-1"),
    ]
    window = window_of(world, records)
    assert (window.outcome, ids_of(window)) == (None, [ask_id(1)])
    assert window.window_start_uuid == "summary-1"
    assert window.candidates[0]["relay_uuid"] == records[2]["uuid"]


def test_the_line_bound_counts_the_window_not_the_file(world):
    """Mutant: count from the file start (the long file below would overflow)."""
    world, tx = reader_world(world)
    limit = dc.RELAY_WINDOW_LINES
    exact = [
        tx.person("boundary", "b-1"),
        tx.result(relay_msg(1)),
        *[
            tx.filler() for _ in range(limit - 1)
        ],  # the relay line and these fill the bound
        tx.person("the reply", "owner-1"),
    ]
    assert window_of(world, exact).outcome is None
    over = [*exact[:-1], tx.filler(), exact[-1]]
    window = window_of(world, over)
    assert (window.outcome, window.candidates) == ("window_overflow", [])
    # more than the bound of lines BEFORE the boundary, then a short window: accepted
    long_file = [
        *[tx.filler() for _ in range(limit + 100)],
        tx.person("boundary", "b-2"),
        tx.result(relay_msg(1)),
        tx.person("the reply", "owner-1"),
    ]
    window = window_of(world, long_file)
    assert (window.outcome, ids_of(window)) == (None, [ask_id(1)])


def test_the_byte_bound_is_one_byte_exact_and_never_truncates(world, monkeypatch):
    """Mutant: drop the byte check (the one-byte-over window would then yield the relay)."""
    world, tx = reader_world(world)
    records = [
        tx.person("boundary", "b-1"),
        tx.result(relay_msg(1)),
        tx.filler(),
        tx.person("the reply", "owner-1"),
    ]
    path = tx.write(*records)
    lines = path.read_bytes().splitlines(keepends=True)
    window_bytes = sum(
        len(line) for line in lines[1:-1]
    )  # strictly between boundary and owner
    rows = {r.ask_id: r for r in world.folded().rows}
    monkeypatch.setattr(dc, "RELAY_WINDOW_BYTES", window_bytes)
    ok = dc._relays_before(path, "owner-1", COORD_SESSION, rows)
    assert (ok.outcome, ids_of(ok)) == (None, [ask_id(1)])
    monkeypatch.setattr(dc, "RELAY_WINDOW_BYTES", window_bytes - 1)
    over = dc._relays_before(path, "owner-1", COORD_SESSION, rows)
    assert (over.outcome, over.candidates) == ("window_overflow", [])


def test_notices_do_not_cut_the_window_but_a_person_and_a_summary_do(world):
    """Mutant: a boundary built from ``_is_human_reply`` alone (a notice would cut the window)."""
    world, tx = reader_world(world)
    kept = window_of(
        world,
        [
            tx.person("boundary", "b-1"),
            tx.result(relay_msg(1)),
            tx.notice(),
            tx.task_notice(),
            tx.person("the reply", "owner-1"),
        ],
    )
    assert (ids_of(kept), kept.window_start_uuid) == ([ask_id(1)], "b-1")
    # a summary the human-reply check does not see as typed words (the host marks it ``isMeta``)
    # is a boundary only through the explicit summary check: Mutant: ``_is_summary`` dropped
    meta_summary = {**tx.summary(), "isMeta": True}
    for cut in (tx.person("a typed line"), tx.summary(), meta_summary):
        window = window_of(
            world,
            [tx.result(relay_msg(1)), cut, tx.person("the reply", "owner-1")],
        )
        assert (window.outcome, window.candidates) == ("no_relay_evidence", [])
        assert window.window_start_uuid == cut["uuid"]


def test_the_boundary_scan_calls_both_the_human_check_and_the_machine_check(
    world, monkeypatch
):
    world, tx = reader_world(world)
    seen: dict[str, int] = {"human": 0, "machine": 0}
    human, machine = dc._is_human_reply, dm.refuse_machine_record

    def watch_human(record):
        seen["human"] += 1
        return human(record)

    def watch_machine(text, ask=None):
        seen["machine"] += 1
        return machine(text, ask)

    monkeypatch.setattr(dc, "_is_human_reply", watch_human)
    monkeypatch.setattr(dm, "refuse_machine_record", watch_machine)
    window_of(
        world,
        [
            tx.result(relay_msg(1)),
            tx.person("a typed line"),
            tx.person("reply", "owner-1"),
        ],
    )
    assert seen["human"] >= 1 and seen["machine"] >= 1


def test_a_relay_only_in_a_notice_record_is_not_counted(world):
    world, tx = reader_world(world)
    carried = tx.person("You have 1 orchestration message.\n" + relay_msg(1))
    window = window_of(world, [carried, tx.person("the reply", "owner-1")])
    assert (window.outcome, window.candidates) == ("no_relay_evidence", [])
    # the string content of a record is never read for relays, only tool_result and assistant text
    plain = tx.person("[ASK-RELAY] " + ask_id(1))
    window = window_of(world, [plain, tx.person("the reply", "owner-1")])
    assert window.candidates == []


@pytest.mark.parametrize("skipped", ["sidechain", "other_session"])
def test_sidechain_and_other_session_records_are_skipped_in_all_three_roles(
    world, skipped
):
    """Three roles, each proved alone. Mutant: ignore ``isSidechain`` / the ``sessionId`` check in
    the reader's walk; every case below then fails (a relay counts, a typed line cuts the window,
    a verbatim text from the skipped record satisfies the shown-question check)."""
    world, tx = reader_world(world)
    skip = getattr(tx, skipped)
    rows = {r.ask_id: r for r in world.folded().rows}
    # relay source: the only relay is in a skipped record after the boundary
    source = window_of(
        world,
        [
            tx.person("boundary", "b-1"),
            skip(tx.result(relay_msg(1))),
            tx.person("the reply", "owner-1"),
        ],
    )
    assert (source.outcome, source.candidates) == ("no_relay_evidence", [])
    # boundary: a skipped typed record does not cut the window that holds a real relay
    kept = window_of(
        world,
        [
            tx.person("boundary", "b-1"),
            tx.result(relay_msg(1)),
            skip(tx.person("a typed line of the skipped record")),
            tx.person("the reply", "owner-1"),
        ],
    )
    assert (ids_of(kept), kept.window_start_uuid) == ([ask_id(1)], "b-1")
    # the record that showed the question: the real text paraphrases it, the skipped text quotes
    # it word for word with the ask id, and only the real one counts
    shown = window_of(
        world,
        [
            tx.person("boundary", "b-1"),
            tx.says(relay_msg(2, "A paraphrase that is not the stored question.")),
            skip(tx.says(relay_msg(2))),
            tx.person("the reply", "owner-1"),
        ],
    )
    assert ids_of(shown) == [ask_id(2)]
    assert shown.question_shown(rows[ask_id(2)]) is False
    # and a skipped assistant text does not hide a real verbatim one
    real = window_of(
        world,
        [
            tx.person("boundary", "b-1"),
            tx.says(relay_msg(2)),
            skip(tx.says("a later paraphrase of the skipped record")),
            tx.person("the reply", "owner-1"),
        ],
    )
    assert real.question_shown(rows[ask_id(2)]) is True


def test_a_relay_in_a_fence_a_quote_tool_input_thinking_or_off_the_line_start_is_not_counted(
    world,
):
    world, tx = reader_world(world)
    marker = f"[ASK-RELAY] {ask_id(1)}"
    texts = [
        f"```\n{marker}\n```",
        f"> {marker}",
        f"  {marker}",
        f"see {marker}",
    ]
    records = [tx.result(t) for t in texts] + [
        tx.says(texts[0]),
        tx.tool_use({"command": f"echo '{marker}'", "note": f"\n{marker}\n"}),
        tx.thinking(f"\n{marker}\n"),
        tx.person("the reply", "owner-1"),
    ]
    window = window_of(world, records)
    assert (window.outcome, window.candidates) == ("no_relay_evidence", [])
    # the same marker on a line of its own is counted
    counted = window_of(
        world, [tx.result("intro\n" + relay_msg(1)), tx.person("r", "owner-1")]
    )
    assert ids_of(counted) == [ask_id(1)]


def test_a_fence_closes_only_on_a_fence_at_least_as_long_and_of_the_same_character(
    world,
):
    """Mutants: close on any fence line (the old toggle); ignore the run length; ignore the character."""
    world, tx = reader_world(world)
    marker = relay_msg(
        1
    )  # a whole relay, so that a counted one would not be dropped as stale
    inside = [
        f"````\n```python\n{marker}\n```\n````",  # a shorter run is content of the fence
        f"```\n~~~\n{marker}\n~~~\n```",  # another character is content of the fence
        f"````\nexample\n```` tail\n{marker}\n````",  # a closing run holds nothing else
    ]
    for text in inside:
        window = window_of(world, [tx.result(text), tx.person("the reply", "owner-1")])
        assert (window.outcome, window.candidates) == ("no_relay_evidence", []), text
    # closed by a run at least as long: the next line is outside the fence and counts
    closed = window_of(
        world,
        [
            tx.result("`````\nexample\n``````\n" + relay_msg(1)),
            tx.person("the reply", "owner-1"),
        ],
    )
    assert ids_of(closed) == [ask_id(1)]


def test_a_relay_in_a_line_that_was_never_read_refuses_the_window(world, monkeypatch):
    """Mutants: ignore the marker of a line over the limit; ignore the marker of an invalid line."""
    world, tx = reader_world(world)
    monkeypatch.setattr(dc, "MAX_RELAY_LINE_BYTES", 2000)
    first = tx.result(relay_msg(1))
    reply = tx.person("the reply", "owner-1")
    # a long line with no marker is no evidence and does not refuse
    quiet = window_of(world, [first, tx.result("x" * 3000), reply])
    assert (quiet.outcome, ids_of(quiet)) == (None, [ask_id(1)])
    # a long line that holds a second relay could be a second fitting ask: refused
    hidden = window_of(world, [first, tx.result(relay_msg(2) + "x" * 3000), reply])
    assert (hidden.outcome, hidden.candidates) == ("window_overflow", [])
    # the same for a line that is not valid JSON
    path = Tx(world).write(first, reply)
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    path.write_text(
        lines[0] + '{"type":"user", [ASK-RELAY] broken\n' + lines[1], encoding="utf-8"
    )
    rows = {r.ask_id: r for r in world.folded().rows}
    broken = dc._relays_before(path, "owner-1", COORD_SESSION, rows)
    assert (broken.outcome, broken.candidates) == ("window_overflow", [])
    # a boundary after the unread line starts a new window that is not refused
    later = window_of(
        world,
        [tx.result(relay_msg(2) + "x" * 3000), tx.person("later talk"), first, reply],
    )
    assert (later.outcome, ids_of(later)) == (None, [ask_id(1)])


def test_a_text_with_more_relay_lines_than_the_cap_is_cut_and_refuses_the_window(world):
    """Mutants: no cap (a region is copied for every relay line); cap off by one."""
    world, tx = reader_world(world, 1)
    cap = dc.MAX_RELAY_LINES_PER_TEXT
    reply = tx.person("the reply", "owner-1")
    # no ``---`` between the blocks: each region would run to the end of the text
    at_cap = "\n".join(relay_msg(1) for _ in range(cap))
    window = window_of(world, [tx.result(at_cap), reply])
    assert (window.outcome, ids_of(window)) == (None, [ask_id(1)])
    over = "\n".join(relay_msg(1) for _ in range(cap + 1))
    window = window_of(world, [tx.result(over), reply])
    assert (window.outcome, window.candidates) == ("window_overflow", [])
    # the scan stops at the cap: the helper reports the cut and holds no more than the cap
    found, cut = dc._relay_lines(over)
    assert (len(found), cut) == (cap, True)
    assert dc._relay_lines(at_cap)[1] is False


def test_a_question_region_is_cut_at_its_byte_cap_and_a_cut_refuses_the_window(
    world, monkeypatch
):
    """Mutants: no region cap (every relay line keeps the rest of the text); cap not applied to the
    size; a cut that is not reported (the competing ask past the cut is dropped, the window stays usable)."""
    world, tx = reader_world(world, 2)
    monkeypatch.setattr(dc, "MAX_RELAY_REGION_BYTES", 100)
    head = f"[ASK-RELAY] {ask_id(1)}\nKind: question Code: q-000001\n\n"
    text = head + "Short?\n" + "pad\n" * 60 + "late words"
    found, cut = dc._relay_lines(text)
    region = found[0][2]
    assert (cut, len(found)) == (True, 1)
    # a region that ends at its ``---`` line or at the end of the text inside the cap is not a cut
    assert dc._relay_lines(head + "Short?\n---\n" + "pad\n" * 60)[1] is False
    assert dc._relay_lines(head + "Short?\nmore\n")[1] is False
    assert region.startswith("Short?") and "late words" not in region
    assert len(region) <= 100
    # the region of every relay line of one text stays under the cap, so the copies stay small
    many = "\n".join(head + "Short?\n" + "pad\n" * 60 for _ in range(5))
    assert all(len(r) <= 100 for _, _, r in dc._relay_lines(many)[0])
    # the cap counts encoded bytes: 100 four-byte characters are 400 bytes, over a cap of 300
    monkeypatch.setattr(dc, "MAX_RELAY_REGION_BYTES", 300)
    wide = head + "Short?\n" + "\U0001f600" * 100
    assert "\U0001f600" not in dc._relay_lines(wide)[0][0][2]
    assert dc._relay_lines(head + "Short?\n" + "\U0001f600" * 20)[0][0][2].endswith(
        "\U0001f600" * 20
    )
    # a competing ask whose question sits past the cut refuses the whole window: ask 1 is not
    # usable alone, and the cut ask is not just dropped as a stale relay
    monkeypatch.setattr(dc, "MAX_RELAY_REGION_BYTES", 200)
    packed = "\n---\n".join([relay_msg(1), relay_msg(2, "pad\n" * 100 + "Question 2?")])
    window = window_of(world, [tx.result(packed), tx.person("reply", "owner-1")])
    assert (window.outcome, window.candidates) == ("window_overflow", [])
    assert window.dropped == []
    # a relay whose region is cut refuses the window even when its own question is also cut
    monkeypatch.setattr(dc, "MAX_RELAY_REGION_BYTES", 10)
    window = window_of(world, [tx.result(relay_msg(1)), tx.person("reply", "owner-1")])
    assert (window.outcome, window.candidates) == ("window_overflow", [])


def test_a_region_of_exactly_the_cap_with_no_closing_line_is_accepted_and_one_byte_more_is_cut():
    """Mutants: a newline counted after the last line of the text (a region of exactly the cap is
    cut); the cap raised by one instead (a capped line followed by a newline is no longer cut)."""
    cap = dc.MAX_RELAY_REGION_BYTES
    head = f"[ASK-RELAY] {ask_id(1)}\nKind: question Code: q-000001\n\n"
    for lead in ("", "Short?\n"):  # a one-line region, then a two-line region
        exact = lead + "x" * (cap - len(lead))
        found, cut = dc._relay_lines(head + exact)
        assert (cut, found[0][2]) == (False, exact)
        assert dc._relay_lines(head + exact + "x")[1] is True
    # a newline that is in the text still counts: a line of exactly the cap before ``---`` is cut
    assert dc._relay_lines(head + "x" * cap + "\n---\n")[1] is True


def test_a_relay_with_a_wrong_code_or_a_stale_question_is_dropped_and_listed(world):
    """Mutants: drop the ``Code:`` comparison; drop the contiguous-question comparison."""
    world, tx = reader_world(world)
    window = window_of(
        world,
        [
            tx.result(
                relay_msg(1, code="q-ffffff")
            ),  # the ledger code of ask 1 is q-000001
            tx.result(relay_msg(2, question="Another question altogether?")),
            tx.result(relay_msg(3)),
            tx.person("the reply", "owner-1"),
        ],
    )
    assert ids_of(window) == [ask_id(3)]
    assert {(d["ask_id"], d["reason"]) for d in window.dropped} == {
        (ask_id(1), "relay_code_mismatch"),
        (ask_id(2), "relay_text_mismatch"),
    }
    assert len(window.dropped) == 2


def test_the_question_is_checked_as_a_contiguous_run_inside_a_packed_tool_result(world):
    world, tx = reader_world(world)
    packed = "\n---\n".join(relay_msg(n) for n in (1, 2, 3))
    # the string form and the block form both parse, and lines after the question are allowed
    for form in ("string", "blocks"):
        window = window_of(
            world,
            [tx.result(packed, form), tx.person("the reply", "owner-1")],
        )
        assert ids_of(window) == [ask_id(1), ask_id(2), ask_id(3)]
        assert window.dropped == []
    # the question of ask 2 sits only in the region of ask 3 (after the ``---`` line): ask 2's own
    # region ends at that line, so its relay is stale and dropped
    swapped = "\n---\n".join(
        [
            relay_msg(1),
            relay_msg(2, "Other words?"),
            relay_msg(3, "Question 3? Question 2?"),
        ]
    )
    window = window_of(world, [tx.result(swapped), tx.person("the reply", "owner-1")])
    assert ids_of(window) == [ask_id(1), ask_id(3)]
    assert [(d["ask_id"], d["reason"]) for d in window.dropped] == [
        (ask_id(2), "relay_text_mismatch")
    ]


def test_an_assistant_text_relay_is_never_checked_against_its_question(world):
    world, tx = reader_world(world)
    paraphrase = relay_msg(1, "A paraphrase that is not the stored question.")
    window = window_of(world, [tx.says(paraphrase), tx.person("the reply", "owner-1")])
    assert ids_of(window) == [ask_id(1)] and window.dropped == []
    rows = {r.ask_id: r for r in world.folded().rows}
    assert (
        window.question_shown(rows[ask_id(1)]) is False
    )  # a paraphrase never shows it


def test_distinct_ids_are_capped_at_32_and_the_same_id_twice_counts_once(world):
    """Mutant: count relays, not distinct ids (17 ids shown twice would overflow)."""
    world, tx = reader_world(world, 33)
    both = [
        rec
        for n in range(1, 18)
        for rec in (tx.result(relay_msg(n)), tx.says(relay_msg(n)))
    ]
    window = window_of(world, [*both, tx.person("the reply", "owner-1")])
    assert window.outcome is None and len(window.candidates) == 17
    many = [tx.result(relay_msg(n)) for n in range(1, 34)]
    over = window_of(world, [*many, tx.person("the reply", "owner-1")])
    assert (over.outcome, over.candidates) == ("window_overflow", [])
    fits = window_of(world, [*many[:32], tx.person("the reply", "owner-1")])
    assert fits.outcome is None and len(fits.candidates) == 32


def test_competitors_are_resolved_from_every_ledger_row_open_closed_or_without_a_code(
    world,
):
    """Mutant: resolve only open rows, or only rows with a code."""
    world.write_asks(real_ask(1), real_ask(2))
    world.write_asks(
        close_event("answered", ask_id(2), "rec-old", by=COORD_BY), root=world.coord
    )
    tx = Tx(world)
    codeless = Row(ask_id=ask_id(3), status="open", code=None, question="Question 3?")
    window = window_of(
        world,
        [
            tx.result("\n---\n".join(relay_msg(n, code=None) for n in (1, 2, 3))),
            tx.person("the reply", "owner-1"),
        ],
        extra=[codeless],
    )
    assert ids_of(window) == [ask_id(1), ask_id(2), ask_id(3)]


def test_a_relayed_id_that_is_not_in_the_ledger_is_listed_as_unresolved(world):
    world, tx = reader_world(world, 1)
    window = window_of(
        world,
        [tx.result(relay_msg(1) + "\n---\n" + relay_msg(9)), tx.person("r", "owner-1")],
    )
    assert ids_of(window) == [ask_id(1)] and window.unresolved == [ask_id(9)]


def test_the_last_assistant_text_decides_whether_the_question_was_shown(
    world, monkeypatch
):
    """R7 inputs. Mutants: a paraphrase does not end the check; a tool_use record counts."""
    world, tx = reader_world(world, 1)
    rows = {r.ask_id: r for r in world.folded().rows}
    verbatim = tx.says(relay_msg(1))
    reply = tx.person("yes", "owner-1")
    shown = window_of(world, [verbatim, reply])
    assert shown.question_shown(rows[ask_id(1)]) is True
    # a later paraphrase without the marker: the last assistant text no longer shows the question
    assert (
        window_of(
            world, [verbatim, tx.says("I asked about the first one."), reply]
        ).question_shown(rows[ask_id(1)])
        is False
    )
    # a tool_use-only or thinking-only record after it is skipped
    assert (
        window_of(
            world, [verbatim, tx.filler(), tx.thinking("hm"), reply]
        ).question_shown(rows[ask_id(1)])
        is True
    )
    # the id or code must be there as well as the question
    bare = tx.says("Question 1?")
    assert window_of(world, [bare, reply]).question_shown(rows[ask_id(1)]) is False
    # an assistant line over the parse limit after the last parsed assistant text counts as unseen
    monkeypatch.setattr(dc, "MAX_RELAY_LINE_BYTES", 2000)
    huge = tx.says("x" * 3000)
    unseen = window_of(world, [verbatim, huge, reply])
    assert unseen.question_shown(rows[ask_id(1)]) is False


def test_the_owner_uuid_must_be_met_exactly_once_as_a_uuid_field(world):
    world, tx = reader_world(world, 1)
    relay = tx.result(relay_msg(1))
    zero = window_of(world, [relay, tx.person("the reply", "someone-else")])
    assert (zero.outcome, zero.candidates) == ("no_relay_evidence", [])
    twice = window_of(
        world, [relay, tx.person("the reply", "owner-1"), tx.person("again", "owner-1")]
    )
    assert (twice.outcome, twice.candidates) == ("no_relay_evidence", [])
    # a later record whose parentUuid holds the string is not a second match
    child = tx.says("done", "asst-9")
    child["parentUuid"] = "owner-1"
    once = window_of(world, [relay, tx.person("the reply", "owner-1"), child])
    assert (once.outcome, ids_of(once)) == (None, [ask_id(1)])


def test_an_owner_record_with_no_marker_and_a_later_paraphrase_are_both_parsed(world):
    world, tx = reader_world(world, 1)
    records = [
        tx.result(relay_msg(1)),
        tx.person("launcher is outside the freeze", "owner-1"),
        tx.says("Recorded: the launcher stays outside the freeze."),
    ]
    window = window_of(world, records)
    assert (window.outcome, ids_of(window)) == (None, [ask_id(1)])


def test_the_reader_refuses_a_symlink_and_a_non_regular_file(world, tmp_path):
    world, tx = reader_world(world, 1)
    path = tx.write(tx.result(relay_msg(1)), tx.person("r", "owner-1"))
    link = path.parent / "link.jsonl"
    link.symlink_to(path)
    rows = {r.ask_id: r for r in world.folded().rows}
    with pytest.raises(dc._Stop) as stop:
        dc._relays_before(link, "owner-1", COORD_SESSION, rows)
    assert stop.value.reason == "not_coordinator_transcript"
    folder = (
        path.parent / "folder.jsonl"
    )  # the suffix passes, so the regular-file check decides
    folder.mkdir()
    with pytest.raises(dc._Stop) as stop:
        dc._relays_before(folder, "owner-1", COORD_SESSION, rows)
    assert (stop.value.reason, stop.value.detail) == (
        "not_coordinator_transcript",
        "not a regular file",
    )


# ------------------------------- the plain-reply gate through the real command (issue 1628, R1-R9)
#
# ``asks answer`` with no ``q-`` code: closes the named ask only when it is the sole open entry
# (R1), or when the coordinator's relay window names it, the owner's words fit its ledger row and
# no other relayed ask fits (R2-R8). Every transcript is compact, as the host writes them.

Q_SHIP = (
    "Which launcher do we ship? Options: - Ship the launcher: now. - Hold the launcher: later. "
    "Recommend: Ship the launcher."
)
Q_BLOCK = "Move the block? Options: - Move the block in both templates: yes. - Leave them alone: no."
Q_THIRD = "Third one? Options: - Alpha path here: a - Beta path here: b"


def code_of(n: int) -> str:
    return f"q-{n:06x}"


def run_with(world: AnswerWorld, records: list[dict], target: str, *flags: str):
    """Write ``records`` as the transcript and run ``asks answer`` on the record ``owner-1``."""
    path = Tx(world).write(*records)
    result = world.run(target, path, "owner-1", *flags)
    return result.exit_code, json.loads(result.output)


def launcher_exchange(tx: Tx, n: int = 10) -> list[dict]:
    """Exchange 1 of the live ledger: the relay only in a tool_result, the coordinator paraphrases."""
    return [
        tx.summary("summary-1"),
        *[tx.filler() for _ in range(30)],
        tx.result(relay_msg(n, Q_LAUNCHER)),
        tx.says("Does the freeze rule also cover the launcher program?"),
        tx.task_notice(),
        tx.notice(),
        tx.person(OWNER_LAUNCHER, "owner-1"),
    ]


def priority_exchange(tx: Tx, n: int = 11, owner: str = "owner-2") -> list[dict]:
    """Exchange 2: the relay in a tool_result and again in assistant text, a notice between."""
    return [
        tx.result(relay_msg(n, Q_PRIORITY)),
        tx.notice(),
        tx.says(relay_msg(n, Q_PRIORITY)),
        tx.task_notice(),
        tx.person(OWNER_PRIORITY, owner),
    ]


@pytest.mark.parametrize("unrelated", [5, 255])
def test_the_two_live_layouts_close_exactly_the_named_ask_with_the_owner_s_exact_words(
    world, unrelated
):
    """REQ-1628001/3. Mutants: the old whole-ledger gate (both replies refused ``ambiguous``);
    fit always false; the window cut at a notice."""
    world.write_asks(
        *[real_ask(n) for n in range(1, unrelated + 1)],
        real_ask(1001, Q_LAUNCHER),
        real_ask(1002, Q_PRIORITY),
    )
    tx = Tx(world)
    first = launcher_exchange(tx, 1001)
    second = [*first, *priority_exchange(tx, 1002)]
    code, out = run_with(world, first, code_of(1001))
    assert (code, out["status"], out.get("match")) == (0, "applied", "named_by_cli"), (
        out
    )
    (line,) = world.lines()
    assert line["event"] == "answered" and line["ask_id"] == ask_id(1001)
    assert (
        line["answer"] == OWNER_LAUNCHER
    )  # the owner's exact words, not the suggestion
    assert line["evidence"]["record_uuid"] == "owner-1"
    assert set(line["evidence"]) == {"record_uuid", "transcript"}
    assert not any("relay" in key for key in line)  # no relay key in the stored line
    open_now = [a for a, s in status_of(world).items() if s == "open"]
    assert len(open_now) == unrelated + 1 and ask_id(1001) not in open_now
    # exchange 2, in the same transcript, with the first reply behind it
    path = Tx(world).write(*second)
    result = world.run(code_of(1002), path, "owner-2")
    out = json.loads(result.output)
    assert (result.exit_code, out["status"], out.get("match")) == (
        0,
        "applied",
        "named_by_cli",
    )
    assert [e["answer"] for e in world.lines()] == [OWNER_LAUNCHER, OWNER_PRIORITY]
    assert world.lines()[1]["evidence"]["record_uuid"] == "owner-2"
    resolved = {r.ask_id: r for r in world.folded().resolved}
    assert resolved[ask_id(1001)].answer == OWNER_LAUNCHER
    assert resolved[ask_id(1002)].answer == OWNER_PRIORITY
    assert resolved[ask_id(1002)].evidence["record_uuid"] == "owner-2"
    assert len([a for a, s in status_of(world).items() if s == "open"]) == unrelated


def test_two_relayed_questions_that_both_fit_leave_both_open_despite_an_explicit_target(
    world,
):
    """Mutant: ``fit`` always true for the named ask, or the competitor check removed."""
    world.write_asks(real_ask(21, Q_SHIP), real_ask(22, Q_BLOCK), real_ask(23, Q_THIRD))
    tx = Tx(world)
    both = [
        tx.person("boundary", "b-1"),
        tx.result(f"{relay_msg(21, Q_SHIP)}\n---\n{relay_msg(22, Q_BLOCK)}"),
        tx.person("ship the launcher and move the block in both templates", "owner-1"),
    ]
    code, out = run_with(world, both, code_of(21))
    assert (code, out["reason"], out["detail"]) == (2, "ambiguous", "several_fit")
    assert world.coord_source.read_bytes() == b""
    assert {c["ask_id"]: c["fits"] for c in out["candidates"]} == {
        ask_id(21): True,
        ask_id(22): True,
    }
    assert status_of(world)[ask_id(21)] == status_of(world)[ask_id(22)] == "open"


def test_a_reply_ending_in_a_question_mark_is_a_context_request_with_no_candidates(
    world,
):
    """Passes on the old code too. Mutants: the ``?`` refusal moved after the relay gate (the reply
    would be refused ``ambiguous`` with ``candidates``), or ``candidates`` added to the
    ``context_request`` output."""
    world.write_asks(real_ask(21, Q_SHIP), real_ask(22, Q_BLOCK))
    tx = Tx(world)
    records = [
        tx.person("boundary", "b-1"),
        tx.result(relay_msg(21, Q_SHIP)),
        tx.person("which launcher do you mean?", "owner-1"),
    ]
    code, out = run_with(world, records, code_of(21))
    assert (code, out["reason"]) == (2, "context_request")
    assert "candidates" not in out  # only an ``ambiguous`` refusal carries them
    (flag,) = world.lines()
    assert (flag["event"], flag["reason"]) == ("flagged", "context_request")
    assert flag["words"] == "which launcher do you mean?"


def test_a_bare_yes_is_accepted_only_when_the_question_was_shown_verbatim(world):
    """Mutant: the byte prefilter skips assistant lines without the marker (the paraphrase below
    would then be invisible and the older verbatim relay would look like the last text)."""
    world.write_asks(real_ask(1), real_ask(2))
    tx = Tx(world)
    shown = [
        tx.person("boundary", "b-1"),
        tx.says(relay_msg(1)),  # the id line and the question word for word
        tx.person("yes", "owner-1"),
    ]
    code, out = run_with(world, shown, code_of(1))
    assert (code, out["status"], out.get("match")) == (0, "applied", "named_by_cli")
    assert world.lines()[0]["answer"] == "yes"
    # a later paraphrase without the marker: the last assistant text no longer shows it
    world.coord_source.write_bytes(b"")  # a fresh ledger copy for the second case
    paraphrase = [
        tx.person("boundary", "b-1"),
        tx.says(relay_msg(1)),
        tx.says("I asked you about the first one."),
        tx.person("yes", "owner-1"),
    ]
    code, out = run_with(world, paraphrase, code_of(1))
    assert (code, out["reason"], out["detail"]) == (
        2,
        "ambiguous",
        "affirmation_unseen",
    )
    assert world.coord_source.read_bytes() == b""


def test_a_competitor_relayed_only_as_a_paraphrased_assistant_text_still_counts(world):
    world.write_asks(real_ask(21, Q_SHIP), real_ask(22, Q_BLOCK))
    tx = Tx(world)
    records = [
        tx.person("boundary", "b-1"),
        tx.result(relay_msg(21, Q_SHIP)),
        tx.says(relay_msg(22, "A paraphrase of the block question.")),
        tx.person("ship the launcher and move the block in both templates", "owner-1"),
    ]
    code, out = run_with(world, records, code_of(21))
    assert (code, out["detail"]) == (2, "several_fit")
    assert world.coord_source.read_bytes() == b""


def test_a_relayed_ask_whose_ledger_row_has_no_code_still_counts_as_a_competitor(
    world, monkeypatch
):
    """R1:F4. Mutant: competitors filtered by code (looked up in ``rows`` instead of
    ``ledger.rows``). An ``asked`` event always has a code, so the row is added to the fold."""
    world.write_asks(real_ask(21, Q_SHIP), real_ask(23, Q_THIRD))
    real_fold = dc.fold

    def with_codeless(pairs):
        folded = real_fold(pairs)
        extra = Row(ask_id=ask_id(22), status="open", code=None, question=Q_BLOCK)
        return dataclasses.replace(folded, rows=[*folded.rows, extra])

    monkeypatch.setattr(dc, "fold", with_codeless)
    tx = Tx(world)
    records = [
        tx.person("boundary", "b-1"),
        tx.result(f"{relay_msg(21, Q_SHIP)}\n---\n{relay_msg(22, Q_BLOCK, code=None)}"),
        tx.person("ship the launcher and move the block in both templates", "owner-1"),
    ]
    code, out = run_with(world, records, code_of(21))
    assert (code, out["detail"]) == (2, "several_fit")
    assert world.coord_source.read_bytes() == b""


def test_refusal_not_open_for_a_closed_named_ask(world):
    world.write_asks(real_ask(21, Q_SHIP), real_ask(22, Q_BLOCK))
    world.write_asks(
        close_event("answered", ask_id(21), "rec-old", by=COORD_BY), root=world.coord
    )
    held = world.coord_source.read_bytes()
    tx = Tx(world)
    records = [
        tx.person("boundary", "b-1"),
        tx.result(relay_msg(21, Q_SHIP)),
        tx.person("ship the launcher", "owner-1"),
    ]
    code, out = run_with(world, records, code_of(21))
    assert (code, out["reason"], out["detail"]) == (2, "ambiguous", "not_open")
    assert world.coord_source.read_bytes() == held


def test_refusal_no_relay_evidence_when_the_named_ask_was_not_relayed(world):
    """REQ-1628004: the command's target is never evidence by itself."""
    world.write_asks(real_ask(21, Q_SHIP), real_ask(22, Q_BLOCK))
    tx = Tx(world)
    records = [
        tx.person("boundary", "b-1"),
        tx.result(relay_msg(22, Q_BLOCK)),  # only the other ask was relayed
        tx.person("ship the launcher", "owner-1"),
    ]
    code, out = run_with(world, records, code_of(21))
    assert (code, out["reason"], out["detail"]) == (2, "ambiguous", "no_relay_evidence")
    assert [c["ask_id"] for c in out["candidates"]] == [ask_id(22)]
    # and a window that a person's typed line cut holds no relay at all
    cut = [
        tx.result(relay_msg(21, Q_SHIP)),
        tx.person("a typed line"),
        tx.person("ship the launcher", "owner-1"),
    ]
    code, out = run_with(world, cut, code_of(21))
    assert (out["detail"], out["candidates"]) == ("no_relay_evidence", [])
    assert world.coord_source.read_bytes() == b""


def test_refusal_target_not_fit_when_only_another_relayed_ask_fits(world):
    world.write_asks(real_ask(21, Q_SHIP), real_ask(22, Q_BLOCK))
    tx = Tx(world)
    records = [
        tx.person("boundary", "b-1"),
        tx.result(f"{relay_msg(21, Q_SHIP)}\n---\n{relay_msg(22, Q_BLOCK)}"),
        tx.person("move the block in both templates", "owner-1"),
    ]
    code, out = run_with(world, records, code_of(21))
    assert (code, out["detail"]) == (2, "target_not_fit")
    assert [c["fits"] for c in out["candidates"]] == [False, True]
    assert world.coord_source.read_bytes() == b""


def test_refusal_no_fit_when_no_relayed_ask_fits(world):
    world.write_asks(real_ask(21, Q_SHIP), real_ask(22, Q_BLOCK))
    tx = Tx(world)
    records = [
        tx.person("boundary", "b-1"),
        tx.result(f"{relay_msg(21, Q_SHIP)}\n---\n{relay_msg(22, Q_BLOCK)}"),
        tx.person("do whatever seems best to you", "owner-1"),
    ]
    code, out = run_with(world, records, code_of(21))
    assert (code, out["detail"]) == (2, "no_fit")
    assert [c["fits"] for c in out["candidates"]] == [False, False]
    assert world.coord_source.read_bytes() == b""


def test_refusal_window_overflow_for_more_than_32_relayed_asks(world):
    world.write_asks(*[real_ask(n) for n in range(1, 35)])
    tx = Tx(world)
    records = [
        tx.person("boundary", "b-1"),
        *[tx.result(relay_msg(n)) for n in range(1, 34)],
        tx.person("question 1 please", "owner-1"),
    ]
    code, out = run_with(world, records, code_of(1))
    assert (code, out["reason"], out["detail"]) == (2, "ambiguous", "window_overflow")
    assert out["candidates"] == [] and world.coord_source.read_bytes() == b""


def test_the_refusal_output_carries_the_candidate_keys_and_the_window_ids(world):
    world.write_asks(real_ask(21, Q_SHIP), real_ask(22, Q_BLOCK))
    tx = Tx(world)
    relay_record = tx.result(f"{relay_msg(21, Q_SHIP)}\n---\n{relay_msg(22, Q_BLOCK)}")
    records = [
        tx.person("boundary", "b-1"),
        relay_record,
        tx.person("ship the launcher and move the block in both templates", "owner-1"),
    ]
    code, out = run_with(world, records, code_of(21))
    assert (code, out["status"], out["reason"]) == (2, "refused", "ambiguous")
    assert (out.get("window_start_uuid"), out.get("owner_record")) == ("b-1", "owner-1")
    assert out["dropped"] == []
    for entry in out["candidates"]:
        assert set(entry) == {"ask_id", "code", "question", "fits", "relay_uuid"}
        assert entry["relay_uuid"] == relay_record["uuid"]
        assert len(entry["question"]) <= 80
    assert world.coord_source.read_bytes() == b""


def test_a_refusal_lists_a_dropped_relay_with_its_reason(world):
    world.write_asks(real_ask(21, Q_SHIP), real_ask(22, Q_BLOCK))
    tx = Tx(world)
    records = [
        tx.person("boundary", "b-1"),
        tx.result(relay_msg(22, "Another question altogether?")),
        tx.person("ship the launcher", "owner-1"),
    ]
    code, out = run_with(world, records, code_of(21))
    assert (code, out["detail"]) == (2, "no_relay_evidence")
    assert out["dropped"] == [{"ask_id": ask_id(22), "reason": "relay_text_mismatch"}]


def test_retrying_an_accepted_recording_is_a_duplicate_and_leaves_the_bytes_alone(
    world,
):
    world.write_asks(real_ask(21, Q_SHIP), real_ask(22, Q_BLOCK), real_ask(23, Q_THIRD))
    tx = Tx(world)
    records = [
        tx.person("boundary", "b-1"),
        tx.result(relay_msg(21, Q_SHIP)),
        tx.person("ship the launcher", "owner-1"),
    ]
    code, out = run_with(world, records, code_of(21))
    assert (code, out["status"]) == (0, "applied")
    held = world.coord_source.read_bytes()
    world.write_asks(real_ask(24))  # the ledger gained another entry since
    again, out = run_with(world, records, code_of(21))
    assert (again, out["status"]) == (0, "duplicate")
    assert world.coord_source.read_bytes() == held


@pytest.mark.parametrize(
    ("owner", "detail"),
    [
        (lambda tx: tx.summary("owner-1"), "summary_record"),
        (lambda tx: tx.sidechain(tx.person("go ahead", "owner-1")), "sidechain_record"),
    ],
)
@pytest.mark.parametrize("path", ["sole_open", "bound_code", "correction"])
def test_a_summary_or_sidechain_record_is_never_the_owner_s_record(
    world, owner, detail, path
):
    """R1:F9. Mutant: drop the check after ``_owner_record`` (the sole-open path would accept the
    summary text as the owner's answer)."""
    world.write_asks(real_ask(1))
    tx = Tx(world)
    flags = {
        "sole_open": (),
        "bound_code": (),
        "correction": ("--corrects", "answered:x"),
    }
    record = owner(tx)
    code, out = run_with(world, [record], code_of(1), *flags[path])
    assert (code, out["status"], out["reason"], out["detail"]) == (
        2,
        "refused",
        "not_owner_record",
        detail,
    )
    assert world.coord_source.read_bytes() == b""
    if path == "bound_code":  # the same refusal when the record binds the code itself
        bound = {**record, "message": {"role": "user", "content": "q-000001: approved"}}
        code, out = run_with(world, [bound], code_of(1))
        assert (code, out["reason"], out["detail"]) == (2, "not_owner_record", detail)


def test_a_refused_then_clarified_exchange_records_the_owner_s_next_reply_only(world):
    """REQ-1628005. The coordinator's suggestion is assistant text: it never reaches the ledger.
    The coordinator's message repeats the relay line, so the owner's clearer reply has relay
    evidence of its own (the window restarts at the owner's refused reply)."""
    world.write_asks(real_ask(21, Q_SHIP), real_ask(22, Q_BLOCK))
    tx = Tx(world)
    relay = tx.result(f"{relay_msg(21, Q_SHIP)}\n---\n{relay_msg(22, Q_BLOCK)}")
    vague = tx.person("do the first one", "owner-1")
    suggestion = "Please reply: ship the launcher (this closes the first question)."
    clarify = [
        tx.person("boundary", "b-1"),
        relay,
        vague,
        tx.says(f"{suggestion}\n{relay_msg(21, Q_SHIP)}"),
        tx.person("ship the launcher", "owner-2"),
    ]
    path = tx.write(*clarify)
    first = world.run(code_of(21), path, "owner-1")
    refusal = json.loads(first.output)
    assert (first.exit_code, refusal["detail"]) == (2, "no_fit")
    # the refusal lists both relayed asks, each with its keys, and says neither fits
    assert {c["ask_id"]: c["fits"] for c in refusal["candidates"]} == {
        ask_id(21): False,
        ask_id(22): False,
    }
    assert all(
        set(c) == {"ask_id", "code", "question", "fits", "relay_uuid"}
        for c in refusal["candidates"]
    )
    assert world.coord_source.read_bytes() == b""
    second = world.run(code_of(21), path, "owner-2")
    out = json.loads(second.output)
    assert (second.exit_code, out["status"]) == (0, "applied")
    (line,) = world.lines()
    assert line["ask_id"] == ask_id(21)  # the right ask: not the other relayed one
    assert line["answer"] == "ship the launcher"
    assert line["evidence"]["record_uuid"] == "owner-2"
    assert status_of(world) == {ask_id(21): "answered", ask_id(22): "open"}
    assert suggestion not in world.coord_source.read_text(encoding="utf-8")


def test_corrects_stays_ungated_and_withdraw_follows_the_same_rules(world):
    # a third open ask keeps ask 22 from being the only open entry after ask 21 is withdrawn
    world.write_asks(real_ask(21, Q_SHIP), real_ask(22, Q_BLOCK), real_ask(23, Q_THIRD))
    tx = Tx(world)
    relay = tx.result(f"{relay_msg(21, Q_SHIP)}\n---\n{relay_msg(22, Q_BLOCK)}")
    fit = [
        tx.person("boundary", "b-1"),
        relay,
        tx.person("drop the ship the launcher one", "owner-1"),
    ]
    code, out = run_with(world, fit, code_of(21), "--withdraw")
    assert (code, out["status"]) == (0, "applied")
    assert world.lines()[0]["event"] == "withdrawn"
    other = [tx.person("boundary", "b-1"), relay, tx.person("never mind it", "owner-1")]
    code, out = run_with(world, other, code_of(22), "--withdraw")
    assert (code, out["detail"]) == (2, "no_fit")
    # a bare "no" follows R7: unseen question refuses, a question shown verbatim is accepted
    bare = [tx.person("boundary", "b-1"), relay, tx.person("no", "owner-1")]
    assert (
        run_with(world, bare, code_of(22), "--withdraw")[1]["detail"]
        == "affirmation_unseen"
    )
    shown = [
        tx.person("boundary", "b-1"),
        tx.says(relay_msg(22, Q_BLOCK)),
        tx.person("no", "owner-1"),
    ]
    code, out = run_with(world, shown, code_of(22), "--withdraw")
    assert (code, out["status"]) == (0, "applied")
    # --corrects is not gated by the relay rule: plain words that fit nothing are recorded
    closing = world.lines()[0]["event_id"]
    words = [tx.person("something that fits no label at all", "owner-1")]
    code, out = run_with(world, words, code_of(21), "--corrects", closing)
    assert (code, out["status"], out.get("match")) == (0, "applied", "named_by_cli")


def test_unrelated_damage_does_not_stop_a_relay_answer_but_an_unresolved_relayed_id_does(
    world,
):
    """R1:F3. Damage that could hide a second open entry stops only the sole-open path."""
    world.write_asks(real_ask(21, Q_SHIP), real_ask(22, Q_BLOCK))
    mirror = world.coord / ".dev" / "decisions" / "issue-5.jsonl"
    mirror.write_bytes(b"{not json\n")
    tx = Tx(world)
    unresolved = [
        tx.person("boundary", "b-1"),
        tx.result(f"{relay_msg(21, Q_SHIP)}\n---\n{relay_msg(29, 'Gone question?')}"),
        tx.person("ship the launcher", "owner-1"),
    ]
    code, out = run_with(world, unresolved, code_of(21))
    assert (code, out["status"], out["reason"]) == (3, "failed", "damaged_source")
    assert world.coord_source.read_bytes() == b""
    resolved = [
        tx.person("boundary", "b-1"),
        tx.result(relay_msg(21, Q_SHIP)),
        tx.person("ship the launcher", "owner-1"),
    ]
    code, out = run_with(world, resolved, code_of(21))
    assert (code, out["status"]) == (0, "applied")
    mirror.unlink()  # with no damage an unresolved relayed id is ignored
    world.coord_source.write_bytes(b"")
    code, out = run_with(world, unresolved, code_of(21))
    assert (code, out["status"]) == (0, "applied")
