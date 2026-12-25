"""The on-demand smoke suite of /sc:handoff: it loads, and its checks can fail.

``superclaude eval run`` starts no model, so a person replays the cases. These
tests keep the manifest readable by ``describe`` and prove the two document
checks against synthetic documents.
"""

from __future__ import annotations

import re
from pathlib import Path

from click.testing import CliRunner

from superclaude.cli.eval.commands import eval_group
from superclaude.cli.eval.expect import Expect
from superclaude.cli.eval.loader import SuiteLoader
from superclaude.cli.review.handoff import contract
from superclaude.cli.review.handoff.roles import load_roles

SUITE = (
    Path(__file__).resolve().parents[3]
    / "src/superclaude/cli/eval/suites/handoff_command_smoke.yaml"
)


def _cases():
    return {spec.id: spec for spec in SuiteLoader().load(SUITE).evals}


def _regexes(case_id: str, mentions: str) -> list[re.Pattern[str]]:
    rows = [row["file"] for row in _cases()[case_id].expects if "file" in row]
    return [re.compile(r["regex"]) for r in rows if mentions in r.get("regex", "")]


def _document(headings, body="- item (observed) [L1]") -> str:
    head = "status: COMPLETE\nlog: session.jsonl\n"
    return head + "".join(f"\n{heading}\n{body}\n" for heading in headings)


def test_describe_accepts_the_suite():
    result = CliRunner().invoke(
        eval_group, ["describe", "--suite", "handoff_command_smoke"]
    )
    assert result.exit_code == 0, result.output


def test_the_suite_has_the_three_cases_and_only_known_checks():
    cases = _cases()
    assert sorted(cases) == ["H1", "H2", "H3"]
    for spec in cases.values():
        assert spec.expects
        for row in spec.expects:
            Expect.from_mapping(row)  # describe does not check these


def test_the_heading_check_wants_the_eleven_headings_in_order():
    (pattern,) = _regexes("H1", "Resume checks")
    headings = list(contract.HEADINGS)
    assert len(headings) == 11
    assert pattern.search(_document(headings))
    for bad in (
        headings[:-1],
        [headings[1], headings[0], *headings[2:]],
        [*headings[:3], "## Extra", *headings[3:]],
        [*headings, "## Extra"],
    ):
        assert not pattern.search(_document(bad)), bad


def test_the_redaction_check_wants_the_marker_on_the_standing_line():
    (pattern,) = _regexes("H2", "Standing instructions")
    standing = contract.STANDING_HEADING
    line = "- Always use db [REDACTED] for the test database. (observed) [L1]"
    goal = "## Goal and current status"
    assert pattern.search(f"status: COMPLETE\n\n{standing}\n{line}\n")
    assert not pattern.search(
        f"status: COMPLETE\n\n{goal}\n{line}\n\n{standing}\n- x\n"
    )


def test_the_suite_names_no_model():
    text = SUITE.read_text(encoding="utf-8").lower()
    assert load_roles().gateway_prefix not in text
    for model in load_roles().models:
        assert model not in text, model
