"""Tests for the Pragmatic helper style and the module that generates it.

The SubagentStart hook sends ``pragmatic-helper.md`` to every helper. Claude Code
keeps only a 2,000-character preview of a hook's ``additionalContext`` above
10,000 characters, so the helper must stay short and must carry the tested
file-saving paragraph.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from superclaude.cli import pragmatic_helper as helper

STYLES = Path(helper.__file__).resolve().parents[1] / "output-styles"
FULL_STYLE = STYLES / "pragmatic.md"
HELPER_STYLE = STYLES / "pragmatic-helper.md"

# Independent reference copy of the paragraph that was tested with tier-2 helpers
# (706 characters: title line, blank line, body line, no trailing newline).
TESTED_PARAGRAPH = (
    "Files you are told to save are tool inputs, not reports.\n"
    "\n"
    "When your task tells you to save a file (a review, an analysis, notes or any other Markdown file at a path your task gives), that file is an input for the next step's tool calls, not a report file. Claude Code's note about not writing report, summary, findings or analysis .md files does not apply to it, because that note itself allows files written as input to another tool. Writing the file with the Write tool is mandatory; returning its content as text instead is a failure. Claude Code does reject a new .md file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS (in any letter case), so never give a saved file one of those names."
)
REQUIRED_HEADINGS = (
    "### Subagent and delegation discipline",
    "### Artifact-based execution and handoffs",
)
STOP_SENTENCE = "WRITE YOUR OUTPUT, THEN STOP."
# The twelve Communication lines the helper style carries (approved 2026-12-11 after a live test).
COMMUNICATION_LINES = (
    "### REQUIRED RESPONSE STYLE. MANDATORY",
    "- Speak in PLAIN ENGLISH.",
    "- Plain English means complete sentences",
    "- No preamble, no cheerleading",
    "- State problems bluntly",
    "#### Plain English and writing conventions (applies to EVERY message)",
    "- Never use em dashes or en-dash ranges",
    "- Never use an internal code, ID, or label",
    "- Use the names that the user and the product use",
    "- Write every named thing as its name",
    "#### How and why questions",
    "- When asked WHY something failed",
)
# Independent copy of the quoting rule (323 characters), added so helper agents quote a person's earlier words.
QUOTE_RULE = (
    "- When a message refers to anything the person said or decided earlier, quote the person's own words verbatim, "
    "with the date and where they said it. Never refer to a past answer or decision indirectly or by a code. "
    "When the words cannot be found, say so plainly and quote the record that exists, labelled with who wrote it."
)
BEGIN, END = helper.BEGIN_MARKER, helper.END_MARKER


def _problems(text: str) -> list[str]:
    """Everything wrong with a helper style text; empty when it is fit to ship."""
    found = []
    if len(text) > 9600:
        found.append(f"over the 9600 character cap: {len(text)}")
    if text.count(TESTED_PARAGRAPH) != 1:
        found.append(
            f"tested paragraph found {text.count(TESTED_PARAGRAPH)} times, not once"
        )
    found += [f"missing {h!r}" for h in REQUIRED_HEADINGS if h not in text]
    if STOP_SENTENCE not in text:
        found.append(f"missing {STOP_SENTENCE!r}")
    found += [
        f"missing Communication line {c!r}"
        for c in COMMUNICATION_LINES
        if c not in text
    ]
    if text.count(QUOTE_RULE) != 1:
        found.append(f"quote rule found {text.count(QUOTE_RULE)} times, not once")
    return found


def test_cap_constant_is_nine_thousand_six_hundred() -> None:
    assert helper.HELPER_MAX_CHARS == 9600


def test_checked_in_helper_is_fit_to_ship() -> None:
    assert _problems(HELPER_STYLE.read_text(encoding="utf-8")) == []


def test_full_style_carries_the_paragraph_once() -> None:
    assert FULL_STYLE.read_text(encoding="utf-8").count(TESTED_PARAGRAPH) == 1


def test_pragmatic_full_style_carries_the_quote_rule_once() -> None:
    assert FULL_STYLE.read_text(encoding="utf-8").count(QUOTE_RULE) == 1


@pytest.mark.parametrize(
    "mutate",
    [
        lambda t: t.replace(QUOTE_RULE, "", 1),
        lambda t: t.replace(QUOTE_RULE, f"{QUOTE_RULE}\n\n{QUOTE_RULE}", 1),
        lambda t: t.replace(QUOTE_RULE, QUOTE_RULE.replace("verbatim", "exactly"), 1),
    ],
    ids=["removed", "duplicated", "reworded"],
)
def test_pragmatic_quote_rule_mutations_of_the_helper_are_caught(mutate) -> None:
    text = HELPER_STYLE.read_text(encoding="utf-8")
    assert _problems(text) == []
    mutated = mutate(text)
    assert mutated != text
    assert any("quote rule" in p for p in _problems(mutated))


def test_pragmatic_quote_rule_outside_every_helper_pair_is_caught() -> None:
    text = FULL_STYLE.read_text(encoding="utf-8")
    pair = f"{BEGIN}\n\n{QUOTE_RULE}\n\n{END}\n"
    assert text.count(pair) == 1
    outside = text.replace(pair, f"{QUOTE_RULE}\n", 1)
    assert any("quote rule" in p for p in _problems(helper.build_helper(outside)))


def test_checked_in_helper_matches_the_generator() -> None:
    expected = helper.build_helper(FULL_STYLE.read_text(encoding="utf-8"))
    assert HELPER_STYLE.read_text(encoding="utf-8") == expected, (
        "pragmatic-helper.md is out of date; run: uv run python src/superclaude/cli/pragmatic_helper.py --write"
    )


def test_one_changed_character_in_the_paragraph_is_caught(tmp_path: Path) -> None:
    text = HELPER_STYLE.read_text(encoding="utf-8")
    altered = text.replace("Files you are told", "Files you are Told", 1)
    assert altered != text
    copy = tmp_path / "pragmatic-helper.md"
    copy.write_text(altered, encoding="utf-8")
    assert any(
        "tested paragraph" in p for p in _problems(copy.read_text(encoding="utf-8"))
    )


def test_padding_past_the_cap_is_caught(tmp_path: Path) -> None:
    text = HELPER_STYLE.read_text(encoding="utf-8")
    padded = text + "x" * (9601 - len(text))
    assert len(padded) > 9600
    copy = tmp_path / "pragmatic-helper.md"
    copy.write_text(padded, encoding="utf-8")
    assert any("9600" in p for p in _problems(copy.read_text(encoding="utf-8")))


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("no markers here\n", "no <!-- helper:begin -->"),
        (f"{BEGIN}\nwork rules\n", "without a matching"),
        (f"{END}\nwork rules\n{BEGIN}\n", "before any"),
        (f"{BEGIN}\n{BEGIN}\nwork rules\n{END}\n{END}\n", "nested"),
        (f"{BEGIN}\n{'x' * 9601}\n{END}\n", "over the 9600 limit"),
    ],
    ids=[
        "no-markers",
        "unclosed-begin",
        "end-before-begin",
        "nested-begin",
        "over-cap",
    ],
)
def test_build_helper_rejects_bad_markers(text: str, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        helper.build_helper(text)


def test_build_helper_joins_blocks_and_drops_frontmatter() -> None:
    source = f"---\nname: Pragmatic\n---\n\nignored\n\n{BEGIN}\n\nfirst\n\n{END}\nignored\n{BEGIN}\nsecond\n{END}\n"
    out = helper.build_helper(source)
    assert out.startswith("---\nname: Pragmatic Helper\n")
    assert out.endswith("\n\nfirst\n\nsecond\n")
    assert "ignored" not in out and "name: Pragmatic\n" not in out
    assert out.count("---") == 2  # the hook's frontmatter strip ends at the first one


@pytest.fixture
def copies(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Point the generator at copies in tmp_path, never at the real styles."""
    source = tmp_path / "pragmatic.md"
    source.write_text(FULL_STYLE.read_text(encoding="utf-8"), encoding="utf-8")
    monkeypatch.setattr(helper, "SOURCE", source)
    monkeypatch.setattr(helper, "TARGET", tmp_path / "pragmatic-helper.md")
    return tmp_path


def test_check_passes_after_write_and_fails_on_drift(
    copies: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    target = copies / "pragmatic-helper.md"
    assert helper.main(["--check"]) == 1  # target missing
    assert helper.main(["--write"]) == 0
    assert target.read_text(encoding="utf-8") == helper.build_helper(
        (copies / "pragmatic.md").read_text(encoding="utf-8")
    )
    assert helper.main(["--check"]) == 0
    capsys.readouterr()
    target.write_text(target.read_text(encoding="utf-8") + "drift\n", encoding="utf-8")
    assert helper.main(["--check"]) == 1
    err = capsys.readouterr().err
    assert str(target) in err and "--write" in err


def test_write_leaves_the_target_byte_identical_on_a_second_run(copies: Path) -> None:
    target = copies / "pragmatic-helper.md"
    assert helper.main(["--write"]) == 0
    first = target.read_bytes()
    assert helper.main(["--write"]) == 0
    assert target.read_bytes() == first


def test_main_reports_a_marker_error_and_exits_one(
    copies: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    (copies / "pragmatic.md").write_text("no markers\n", encoding="utf-8")
    assert helper.main(["--write"]) == 1
    assert "no <!-- helper:begin -->" in capsys.readouterr().err
    assert not (copies / "pragmatic-helper.md").exists()
