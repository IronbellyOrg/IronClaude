"""Drift guard for the open questions rule in pragmatic.md.

Pure file-content assertions on the Pragmatic output style, the sweep skill and the
subagent hook script: the section "Open questions at the end of every reply", its rules,
the four response-template examples that end with the block, the sweep exception
sentence in the style and the skill, and the hook that injects the whole style into
subagents. No HOME file, no network, no subprocess.
"""

from pathlib import Path

import pytest

_ROOT = Path(__file__).resolve().parents[2] / "src" / "superclaude"
_STYLE = _ROOT / "output-styles" / "pragmatic.md"
_SKILL = _ROOT / "skills" / "sc-sweep-protocol" / "SKILL.md"
_HOOK = _ROOT / "hooks" / "scripts" / "pragmatic-subagent.js"

_SECTION_HEADING = "#### Open questions at the end of every reply"
_BLOCK_HEADING = "**Open questions for you:**"
_TEMPLATE_NAMES = [
    "**Simple answer**",
    "**Normal answer**",
    "**Wrap-up**",
    "**Multi-point reply**",
]

# One short stable phrase per rule of the section.
_RULE_PHRASES = [
    ("block-comes-last", "as its last part, after the DONE / NEXT table"),
    ("block-heading", "Open questions for you"),
    ("none-when-empty", 'reads "None."'),
    ("none-is-not-padding", "A block that reads"),
    ("numbered-items-never-a-table", "numbered item, never in a table"),
    ("plain-name-first", "the plain name first, then the issue or pull request number"),
    ("background", "the background in a line or two"),
    ("options", "the options"),
    ("recommendation", "your recommendation"),
    ("answer-lines", "one line per possible answer"),
    ("yes-no-lines", '("Yes: ..." and "No: ...")'),
    ("quote-it", "Quote it."),
    ("file-path", "`.dev/open-asks.md`"),
    ("create-on-first-question", "Create the file when you ask the first question"),
    ("write-entry-when-first-asked", "write the entry when you first ask it"),
    ("read-before-every-reply", "Read the file before every reply."),
    ("reject-symlink-or-tracked-file", "check that it is not a symbolic link"),
    ("reject-symlinked-dev-folder", "and that `.dev` is not one either"),
    ("missing-file", "A missing file means no question is open."),
    ("removal-answered", "Remove an entry only when the user answers it"),
    ("removal-handed-off", "or says it has been handed to someone else"),
    ("removal-drop-for-good", "and then drop it for good"),
    ("never-committed", "The file is never committed"),
    ("exclude-file", "`git rev-parse --git-path info/exclude`"),
    (
        "own-work-only",
        "List only questions about work this session started or was assigned.",
    ),
    ("no-question-tool", "Never use a question tool."),
    ("one-new-question", "A new question is still asked one at a time"),
    ("precedence", "the block still follows it"),
    (
        "scope-top-level",
        "This section binds the top-level session that talks to the user.",
    ),
    (
        "subagent-never-keeps-file",
        "A subagent or worker never keeps `.dev/open-asks.md`",
    ),
    ("subagent-returns-to-parent", "It returns its questions to its parent"),
    ("worker-decision-needed", "`DECISION NEEDED:`"),
]


def _text() -> str:
    return _STYLE.read_text(encoding="utf-8")


def _section() -> str:
    text = _text()
    start = text.index(_SECTION_HEADING)
    end = text.index("\n#### Response templates", start)
    return text[start:end]


def _templates_part() -> str:
    text = _text()
    start = text.index("#### Response templates")
    return text[start : text.index("\n## ", start)]


def _examples() -> dict[str, str]:
    part = _templates_part()
    starts = [part.index(name) for name in _TEMPLATE_NAMES]
    assert starts == sorted(starts)
    ends = starts[1:] + [len(part)]
    return {
        name: part[begin:end] for name, begin, end in zip(_TEMPLATE_NAMES, starts, ends)
    }


def _after_block_heading(example: str) -> list[str]:
    """The non-empty lines after the block heading, without the quote marks."""
    assert example.count(_BLOCK_HEADING) == 1
    tail = example.split(_BLOCK_HEADING, 1)[1]
    lines = [line.lstrip("> ").strip() for line in tail.splitlines()]
    return [line for line in lines if line]


def test_section_exists_once_between_status_and_templates():
    text = _text()
    assert text.count(_SECTION_HEADING) == 1
    status = text.index("#### Status and wrap-ups")
    section = text.index(_SECTION_HEADING)
    templates = text.index("#### Response templates")
    assert status < section < templates


@pytest.mark.parametrize(
    "phrase", [p for _, p in _RULE_PHRASES], ids=[i for i, _ in _RULE_PHRASES]
)
def test_section_carries_rule(phrase):
    assert phrase in _section()


def test_heading_does_not_contain_the_banned_phrase():
    text = _text()
    assert "**Open questions waiting on you:**" not in text
    assert "waiting on you" not in _BLOCK_HEADING
    section = _section()
    for line in section.splitlines():
        if "waiting on you" in line:
            assert line.startswith("- Never point elsewhere")
    assert "waiting on you" in section


def test_length_bullet_says_the_block_does_not_count():
    assert (
        "The open questions block does not count toward this limit either." in _text()
    )


@pytest.mark.parametrize("name", _TEMPLATE_NAMES)
def test_template_example_ends_with_the_block(name):
    example = _examples()[name]
    after = _after_block_heading(example)
    if name == "**Wrap-up**":
        assert len(after) == 3
        assert after[0].startswith("1. ")
        assert after[1].startswith("Yes:")
        assert after[2].startswith("No:")
    else:
        assert after == ["None."]


def test_block_comes_after_the_last_body_line_of_each_example():
    examples = _examples()
    for name in ("**Simple answer**", "**Normal answer**"):
        example = examples[name]
        assert example.index(_BLOCK_HEADING) > example.rindex("| NEXT |")
    wrap_up = examples["**Wrap-up**"]
    assert wrap_up.index(_BLOCK_HEADING) > wrap_up.index("**My recommendation:**")
    multi = examples["**Multi-point reply**"]
    second = multi.rindex("**2.")
    between = multi[second : multi.index(_BLOCK_HEADING)]
    assert "restart Claude Code." in between


def test_scope_sentence_and_templates_intro():
    assert "binds the top-level session" in _section()
    intro = _templates_part().split(_TEMPLATE_NAMES[0], 1)[0]
    assert "after the counts and the report path in the exempt reply" in intro


def test_style_sweep_exception_carries_the_block_sentence():
    lines = [
        line
        for line in _text().splitlines()
        if line.startswith("  - Sweep chat-summary exception.")
    ]
    assert len(lines) == 1
    assert "is still required at the end of that reply" in lines[0]


def test_skill_exempt_reply_carries_the_block_sentence():
    skill = _SKILL.read_text(encoding="utf-8")
    start = skill.index("**Exempt reply.**")
    part = skill[start : skill.index("**What establishes the assignment.**", start)]
    assert "is still printed after the counts and the report path" in part


def test_no_em_or_en_dash_in_the_style():
    text = _text()
    for dash in (chr(0x2014), chr(0x2013)):
        assert dash not in _section()
        assert dash not in text


def test_subagent_hook_injects_the_whole_style():
    source = _HOOK.read_text(encoding="utf-8")
    assert "source.replace(/^---[\\s\\S]*?---\\s*/, '')" in source
    assert "additionalContext" in source
    assert "slice(" not in source
    assert "split(" not in source
