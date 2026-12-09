95e9e2a425c28bb01104c87446fb88a86433939a
Review one task for spec compliance.

Task brief: ## Task 5: Add tests/commands/test_pragmatic_open_asks.py

Depends on: Task 2, Task 3, Task 4

Create `tests/commands/test_pragmatic_open_asks.py` in the shape of `tests/commands/test_pragmatic_plain_english.py`: a module docstring, a `_STYLE` path to `src/superclaude/output-styles/pragmatic.md`, plus paths to `src/superclaude/skills/sc-sweep-protocol/SKILL.md` and `src/superclaude/hooks/scripts/pragmatic-subagent.js`, and pure file-content assertions with no HOME file, network or subprocess. Tests to include:

- The section heading exists once and sits between "#### Status and wrap-ups" and "#### Response templates".
- The section contains each rule by a short stable phrase: the block comes last after the DONE / NEXT table; the heading "Open questions for you"; "None."; "A block that reads"; numbered items and never a table; plain name first then the number; "Quote it."; `.dev/open-asks.md`; "Read the file before every reply."; "A missing file means no question is open."; "Remove an entry only when the user answers it"; "Create the file when you ask the first question"; the parts of a question (background, options, recommendation, "one line per possible answer"); "never committed"; `git rev-parse --git-path info/exclude`; only questions about work this session started or was assigned; "Never use a question tool."; the new-question-one-at-a-time sentence; the precedence phrase "the block still follows it"; and the sentence that a subagent or worker never keeps `.dev/open-asks.md`, returns its questions to its parent and ends with "DECISION NEEDED:".
- The heading does not contain the banned phrase: "**Open questions waiting on you:**" is not in the style, and every occurrence of "waiting on you" in the new section is inside the ban bullet.
- The response-length bullet says the block does not count toward the limit.
- Each of the four response-template examples (cut the "Response templates" section at the four bold template names; the last example ends at the end of its blockquote or at the next "\n## ") contains "**Open questions for you:**", and everything after that heading belongs to the block: in the Simple answer, Normal answer and Multi-point examples the text after the heading is the block reading "None."; in the Wrap-up example only the numbered item with its "Yes:" and "No:" lines follows. The heading comes after the last "| NEXT |" row (Simple answer, Normal answer), after "**My recommendation:**" (Wrap-up) and after the answer line of "**2." (Multi-point). The "Yes:" and "No:" check runs on the text after the block heading.
- The scope sentence in the section binds only the top-level session, and the templates introduction says the block follows the counts and the report path in the exempt reply.
- The sweep exception sub-bullet of the style and the "Exempt reply" part of the skill both carry the block sentence (phrases "is still required at the end of that reply" and "is still printed after the counts and the report path").
- The new section and the whole style file contain no em dash and no en dash (use `chr(0x2014)` and `chr(0x2013)` so the test file itself stays free of them).
- `pragmatic-subagent.js` strips only the frontmatter and injects the whole body: its source contains `source.replace(/^---[\s\S]*?---\s*/, '')` and `additionalContext`, and contains no `slice(` or `split(` call, so the new section reaches subagents without a JS change.

Acceptance criteria:
- T5.AC1: `uv run pytest tests/commands/test_pragmatic_open_asks.py -q` passes, and fails if the section heading, the `.dev/open-asks.md` rule, the removal rule, the precedence phrase, the sweep sentence in the style or the skill, or one of the four template blocks is removed or moved above the last body line (confirm at least two of these by a temporary local edit that is reverted before finishing).
- T5.AC2: `uv run ruff check tests/commands/test_pragmatic_open_asks.py` and `uv run ruff format --check tests/commands/test_pragmatic_open_asks.py` report nothing to fix.
Global constraints: - Edit only the files named in the tasks. Never edit the installed `~/.claude/output-styles/pragmatic.md`, and never stage anything under `.claude/` (gitignored sync output of `src/`).
- `src/superclaude/hooks/scripts/pragmatic-subagent.js` is not edited: it strips the frontmatter and injects the whole style body into every subagent, so the scope sentence written in the style (the rule binds the top-level session only) is what keeps subagents from printing the block.
- The style rule that starts "- EVERY response includes a DONE / NEXT table." stays exactly one primary bullet plus four sub-bullets, and the pinned sentences of that rule stay word for word, including "in any other response it closes the response" (pragmatic.md line 22) and "Non-exempt replies keep the ordinary table and its placement" (pragmatic.md line 25). The block is made to follow them by a precedence sentence in the new section, not by editing them.
- Counted text in the style stays true (tests/commands/test_sweep_command.py lines 552-556, 622-624 and 627-632): "Except for the sweep chat-summary exception above," occurs exactly 6 times and never inside the primary rule (new text must not reuse that phrase), "non-exempt example" occurs exactly 4 times (never write "non-exempt examples"), "| Status | Result |" occurs 4 times and "| NEXT | None. |" twice.
- No em dash and no en dash anywhere in the style text. The sweep skill must not contain the words stop, retry, release, merge or removal (a test bans them) and must not contain the path `src/superclaude/`.
- Chosen form for an empty list: the block is always printed and reads "None.". Chosen heading: "**Open questions for you:**" (the phrase "waiting on you" is banned inside the section, so the heading must not contain it).
- Chosen rule for the file: `.dev/open-asks.md` is never committed. It is kept out of git by adding one line to the file that `git rev-parse --git-path info/exclude` prints, not by editing `.gitignore`. `.dev/tasks/` stays staged as the owner rule says; this file is a different path.
- Steps that belong to the session after this plan is implemented and are not tasks here: commit, push, `/sc:pr-submit --monitor 3`, then writing `.dev/issues/pragmatic-open-asks/result.md` (outcome, pull request link, what changed, anything not done) and telling the coordinator that the pull request is open. They need the pull request link, which this plan is barred from creating.
Start sha: 95e9e2a425c28bb01104c87446fb88a86433939a
Diff against the start snapshot: === new untracked file: tests/commands/test_pragmatic_open_asks.py ===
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
=== new untracked file: .dev/tasks/to-do/TASK-WF-implementTheBrie-20261204-013653/artifacts/t5-checks.log ===
## baseline
============================== 43 passed in 0.09s ==============================
## mutation 1: removal rule removed
========================= 1 failed, 42 passed in 0.12s =========================
## mutation 2: closing line added after the Simple answer block
========================= 1 failed, 42 passed in 0.13s =========================
## mutation 3: sweep sentence removed from the skill
========================= 1 failed, 42 passed in 0.13s =========================
## mutation 4: precedence phrase removed
========================= 1 failed, 42 passed in 0.12s =========================
## mutation 5: Wrap-up block moved above My recommendation
========================= 2 failed, 41 passed in 0.13s =========================
## restored
============================== 43 passed in 0.10s ==============================
src/superclaude/output-styles/pragmatic.md: OK
src/superclaude/skills/sc-sweep-protocol/SKILL.md: OK
## ruff
All checks passed!
1 file already formatted
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
