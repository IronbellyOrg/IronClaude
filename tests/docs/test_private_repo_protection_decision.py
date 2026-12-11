"""Pin the rules of the private-repository protection decision record (issue 839).

The tests read the latest bounded block of the page (the lines from the last
"Decision record rev N" header to its "End of decision record rev N" marker), so a
later revision added to the page as a new block is pinned in the same way.
"""

import re
from pathlib import Path

import pytest

_REPO = Path(__file__).resolve().parents[2]
_PAGE = _REPO / "docs" / "developer-guide" / "private-repo-protection-decision.md"

_HEADER = re.compile(r"^Decision record rev (\d+)$")
_END = re.compile(r"^End of decision record rev (\d+)$")

_SENTENCE = (
    "This decision record does not authorize billing changes, an upgrade click, "
    "repository transfers, visibility changes, or ruleset application. Each "
    "operational step needs separate approval. No repository may be made public for "
    "this purpose. The #900 choice to keep the approvers list in public IronClaude "
    "is not reopened."
)
_STALENESS = (
    "A later revision may replace this one; the canonical copy is the latest "
    "unsuperseded revision on #839."
)
_OPEN_ROUTE = "How these repositories get protection is not decided."
_SECTIONS = [
    "Reason",
    "Options considered",
    "Facts requiring refresh before reliance",
    "Refresh log",
    "Follow-ups",
    "Open questions",
    "Risks",
]
_STATUSES = {"proposed", "confirmed", "superseded"}


def _page_text():
    return _PAGE.read_text(encoding="utf-8")


def _latest_block(text):
    """Return the lines of the latest bounded block; raise if it has no end marker."""
    lines = text.splitlines()
    headers = [
        (i, m.group(1)) for i, line in enumerate(lines) if (m := _HEADER.match(line))
    ]
    assert headers, "the page has no 'Decision record rev N' header"
    start, number = headers[-1]
    for end in range(start + 1, len(lines)):
        found = _END.match(lines[end])
        if found and found.group(1) == number:
            return lines[start : end + 1]
    raise AssertionError(
        f"the latest block (rev {number}) is unterminated: no end marker"
    )


def _next_nonblank(block, index):
    return next((line for line in block[index + 1 :] if line.strip()), None)


def _value(block, key):
    values = [line[len(key) :].strip() for line in block if line.startswith(key)]
    return values


def _section(block, name):
    """Lines under '## <name>' up to the next '## ' heading."""
    heading = f"## {name}"
    assert heading in block, f"the block has no '{heading}' section"
    rest = block[block.index(heading) + 1 :]
    stop = next((i for i, line in enumerate(rest) if line.startswith("## ")), len(rest))
    return rest[:stop]


def check_paired(text):
    open_number = None
    seen = 0
    for line in text.splitlines():
        header, end = _HEADER.match(line), _END.match(line)
        if header:
            assert open_number is None, "a header comes before the previous block ended"
            open_number, seen = header.group(1), seen + 1
        elif end:
            assert open_number == end.group(1), (
                "an end marker has no matching header before it"
            )
            open_number = None
    assert seen, "the page has no header"
    assert open_number is None, "a header has no end marker"


def check_sentence(block):
    assert _next_nonblank(block, 0) == _SENTENCE, (
        "the not-authorized sentence is not first"
    )
    assert "\n".join(block).count(_SENTENCE) == 1, (
        "the not-authorized sentence is not once"
    )


def check_staleness(block):
    assert _SENTENCE in block, "the not-authorized sentence is missing"
    assert _next_nonblank(block, block.index(_SENTENCE)) == _STALENESS


def check_status(block):
    values = _value(block, "Status:")
    assert len(values) == 1, "expected exactly one Status line"
    assert values[0] in _STATUSES, (
        f"status {values[0]!r} is not one of {sorted(_STATUSES)}"
    )
    return values[0]


def check_decision(block):
    has_decision = bool(_value(block, "Decision:"))
    assert has_decision == (check_status(block) == "confirmed"), (
        "a Decision: line must exist if and only if the status is confirmed"
    )


def check_confirmed_lines(block):
    if check_status(block) == "confirmed":
        for key in ("Direction:", "Spending:", "Route:", "Execution:", "Evidence:"):
            assert _value(block, key), f"a confirmed block needs a {key} line"


def check_open_route(block):
    for i, line in enumerate(block):
        if line == "Route: open":
            assert _next_nonblank(block, i) == _OPEN_ROUTE, (
                "Route: open needs the printed sentence"
            )


def check_dependencies(block):
    lines = _value(block, "Recommendation depends on:")
    assert len(lines) == 1, "expected one 'Recommendation depends on:' line"
    listed = set(re.findall(r"\bF\d+\b", lines[0]))
    cited = set(
        re.findall(
            r"\bF\d+\b",
            "\n".join(
                _section(block, "Reason") + _section(block, "Options considered")
            ),
        )
    )
    assert cited <= listed, (
        f"cited but not listed as a dependency: {sorted(cited - listed)}"
    )


def check_section_order(block):
    positions = [
        block.index(f"## {name}") for name in _SECTIONS if f"## {name}" in block
    ]
    assert len(positions) == len(_SECTIONS), "a required section is missing"
    assert positions == sorted(positions), "the sections are out of order"


@pytest.fixture(scope="module")
def block():
    return _latest_block(_page_text())


def test_blocks_are_paired():
    check_paired(_page_text())


def test_not_authorized_sentence_is_first_and_once(block):
    check_sentence(block)


def test_staleness_line_follows_the_sentence(block):
    check_staleness(block)


def test_one_status_with_a_known_value(block):
    check_status(block)


def test_decision_line_only_when_confirmed(block):
    check_decision(block)


def test_confirmed_block_has_its_lines(block):
    check_confirmed_lines(block)


def test_open_route_is_followed_by_the_printed_sentence(block):
    check_open_route(block)


def test_recommendation_dependencies_cover_reason_and_options(block):
    check_dependencies(block)


def test_sections_are_in_order(block):
    check_section_order(block)


def _record(number, status="proposed", extra=()):
    lines = [
        f"Decision record rev {number}",
        _SENTENCE,
        _STALENESS,
        f"Status: {status}",
        *extra,
        f"End of decision record rev {number}",
    ]
    return "\n\n".join(lines)


_CONFIRMED_LINES = (
    "Decision: A",
    "Direction: A, confirmed",
    "Spending: given",
    "Route: fixed",
    "Execution: pending",
    "Evidence: a comment link",
)


def _run_rules(text):
    block = _latest_block(text)
    check_paired(text)
    check_sentence(block)
    check_staleness(block)
    check_decision(block)
    check_confirmed_lines(block)


@pytest.mark.parametrize(
    ("text", "message"),
    [
        (_record(1, extra=("Decision: A",)), "Decision:"),
        (_record(1) + "\n\n" + _record(2, "confirmed", _CONFIRMED_LINES), None),
        (_record(1) + "\n\n" + _record(2).rsplit("\n\n", 1)[0], "unterminated"),
    ],
    ids=[
        "decision-while-proposed",
        "two-compliant-blocks",
        "unterminated-second-block",
    ],
)
def test_rules_on_strings(text, message):
    if message is None:
        _run_rules(text)
    else:
        with pytest.raises(AssertionError, match=message):
            _run_rules(text)


_FIGURE = re.compile(
    r"\d+\s+(?:\w+\s+){0,2}(?:seats?|repositor(?:y|ies)|in total|live|archived)"
)
_LABEL = re.compile(r"observed|unverified|historical")
_ID = re.compile(r"\b(?:F\d+|FU-\d+|Q-\d+|R-\d+)\b")
_OWNER = re.compile(r"\bscribe\b", re.IGNORECASE)
_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
_PAGE_FILE = "private-repo-protection-decision.md"
_GUIDES = _REPO / "docs" / "developer-guide"


def _is_figure(line):
    return bool(re.search(r"\bUSD\b", line) or _FIGURE.search(line))


def _first_cells(block):
    return {m.group(1) for line in block if (m := re.match(r"\| (\S+) \|", line))}


def test_every_figure_carries_a_label(block):
    bare = [line for line in block if _is_figure(line) and not _LABEL.search(line)]
    assert not bare, f"figures without observed, unverified or historical: {bare}"


def test_every_id_is_defined_by_a_table_row(block):
    tokens = set(_ID.findall("\n".join(block)))
    assert tokens - _first_cells(block) == set()


def test_no_owner_is_an_assumed_agent(block):
    text = "\n".join(block)
    assert not _OWNER.search(text)
    assert "#839 worker" not in text


def test_page_links_resolve_and_never_enter_dev():
    for target in _LINK.findall(_page_text()):
        if target.startswith(("http", "#")):
            continue
        assert ".dev/" not in target and not target.startswith(".dev"), target
        assert (_PAGE.parent / target.split("#")[0]).is_file(), target


def test_guide_and_index_link_to_the_page():
    guide = (_GUIDES / "branch-protection-multi-repo.md").read_text(encoding="utf-8")
    index = (_GUIDES / "documentation-index.md").read_text(encoding="utf-8")
    assert f"]({_PAGE_FILE})" in guide
    assert index.count(f"]({_PAGE_FILE})") == 2


@pytest.mark.parametrize(
    ("text", "is_figure"),
    [
        ("A stale price or seat count drives the money call", False),
        ("13 seats, unverified as of 2026-12-11", True),
        ("46 in total, 45 live, 1 archived", True),
    ],
)
def test_figure_pattern_on_strings(text, is_figure):
    assert bool(_FIGURE.search(text)) is is_figure


@pytest.mark.parametrize(
    ("text", "found"),
    [("REQ-14", False), ("REQ-34", False), ("Q-14", True)],
)
def test_id_pattern_on_strings(text, found):
    assert bool(_ID.search(text)) is found


def test_owner_rule_ignores_a_longer_word():
    assert not _OWNER.search("described")
    assert _OWNER.search("The Scribe posts it")
