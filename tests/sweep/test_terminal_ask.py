"""Three free regression cases for terminal asks, end to end (issue 980, Task 8).

C1 a worker with no Dispatch ends on a ``DECISION NEEDED:`` line; C2 a worker stopped at a
pending interactive selection ("Push merge?" with Yes, No, chat); C3 a worker ends on a plain
statement that holds a grey-suggestion-like phrase and no marker. Each fixture is a transcript
read by the real tail reader, then classified by ``classify_all`` and printed by ``render`` and
``to_json``. The fixtures are hand-built in the record shape of a real transcript; see
``fixtures/SOURCES.md``.
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from superclaude.cli.sweep import report
from superclaude.cli.sweep.classify import classify_all
from superclaude.cli.sweep.models import SourceCoverage, SweepContext, SweepInput
from superclaude.cli.sweep.probes import read_transcript_tail

FIXTURES = Path(__file__).parent / "fixtures"
# (file stem, session id written inside the records). An ask id is built from the stem, the
# row id from the session id, as for a real transcript where the two are equal.
C1 = ("synthetic-ask-c1-marker", "00000000-0000-4000-8000-0000000000c1")
C2 = ("synthetic-ask-c2-selection", "00000000-0000-4000-8000-0000000000c2")
C3 = ("synthetic-ask-c3-grey", "00000000-0000-4000-8000-0000000000c3")
NOW = datetime(2026, 11, 8, 12, 0, tzinfo=timezone.utc)
ASKS_HEADING = "## Asks waiting for the owner"


def _run(*cases: tuple[str, str]):
    """Read the fixtures with the real tail reader, then classify them with no Orca row."""
    tails = [read_transcript_tail(FIXTURES / f"{stem}.jsonl") for stem, _ in cases]
    inp = SweepInput(
        orca_rows=(),
        contracts=(),
        transcripts=tuple(tails),
        tab_map=(),
        worktrees=(),
        sources=(SourceCoverage("ccsession orca-tabs", "read", None, None),),
        orca_available=True,
        orca_binary="orca-ide",
        orca_version=None,
        truncated=False,
        collected_start=NOW,
        collected_end=NOW,
    )
    ctx = SweepContext(
        now=NOW,
        window=timedelta(hours=6),
        window_start=NOW - timedelta(hours=6),
        root=Path("/sweep-root"),
        runs=("R1",),
    )
    return classify_all(inp, ctx), ctx


def _ask_rows(result) -> list[str]:
    return [
        c.row.row_id for c in result.rows if c.classification.rule == "terminal_ask"
    ]


def _asks_section(text: str) -> str:
    return text.split(ASKS_HEADING, 1)[1].split("\n## ", 1)[0]


def test_c1_marker_ask_without_a_dispatch_is_one_terminal_ask_row():
    result, ctx = _run(C1)
    assert _ask_rows(result) == [f"transcript:{C1[1]}"]
    section = _asks_section(report.render(result, ctx))
    assert f"ask1:{C1[0]}:rec:00000000-0000-4000-8000-0000000001a2#0" in section
    assert "Merge pull request 12 into integration?" in section
    asks = report.to_json(result, ctx, "/r.md")["asks"]
    assert [a["kind"] for a in asks] == ["marker"]
    assert asks[0]["age_seconds"] == 1200 and asks[0]["past_limit"] is True


def test_c2_pending_selection_is_one_terminal_ask_row_with_all_options_in_order():
    result, ctx = _run(C2)
    assert _ask_rows(result) == [f"transcript:{C2[1]}"]
    section = _asks_section(report.render(result, ctx))
    assert "Push merge?" in section
    assert "1. Yes; 2. No; 3. chat" in section
    assert f"ask1:{C2[0]}:tu:toolu_01PUSHMERGE" in section
    asks = report.to_json(result, ctx, "/r.md")["asks"]
    assert len(asks) == 1  # the api-request-blob copy is not a second ask
    assert [o["label"] for o in asks[0]["options"]] == ["Yes", "No", "chat"]


def test_c3_grey_suggestion_like_text_without_a_marker_yields_no_ask():
    result, ctx = _run(C3)
    assert _ask_rows(result) == []
    section = _asks_section(report.render(result, ctx))
    assert report.ASKS_NONE in section
    assert "merge the pull request" not in section
    assert report.to_json(result, ctx, "/r.md")["asks"] == []


def test_the_three_cases_together_give_two_asks_and_not_the_third():
    result, ctx = _run(C1, C2, C3)
    assert sorted(_ask_rows(result)) == [f"transcript:{C1[1]}", f"transcript:{C2[1]}"]
    assert len(report.to_json(result, ctx, "/r.md")["asks"]) == 2


@pytest.mark.parametrize("case", [C1, C2, C3], ids=["c1", "c2", "c3"])
def test_each_fixture_file_is_readable_by_the_real_tail_reader(case):
    tail = read_transcript_tail(FIXTURES / f"{case[0]}.jsonl")
    assert tail.readable and tail.session_id == case[1] and tail.tail_complete
