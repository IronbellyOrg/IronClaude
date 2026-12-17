"""The two item templates and ``render`` of ``lib/texts.py`` (design section 15, "The parts of a rendering").

Golden files hold the exact bytes of four rendered entries; made-up ids, names and urls only. The goldens hold a date
(a calendar year is a four-digit token that the strict id rule refuses), so each is scanned non-strict and again strict
with the due phrase taken out.
"""

import copy
import re

import pytest

from .idrules import string_problems
from .loader import FIXTURES, SKILL, load_lib

texts = load_lib("texts")
journal = load_lib("journal")

GOLDEN = FIXTURES / "golden"
TEMPLATES = SKILL / "templates" / "build"
SUBTASK = (TEMPLATES / "item-subtask.md").read_text(encoding="utf-8")
PARENT = (TEMPLATES / "item-parent.md").read_text(encoding="utf-8")
DUE = "15 January 2027 at 10:00 UTC"
HEAD = "Sample iteration 9: Lanterns and harbors"
SYNC_PREFIX = 'Sync reference: ["sample", "sample-iteration-9", '
TIME_LINE = "- Time for this work is logged on this task"

FACTS = {
    "team_slug": "sample",
    "iteration_key": "sample-iteration-9",
    "iteration_title": "Iteration 9",
    "item_prefix": "Sample",
    "status_open": "to do",
    "priority": 2,
    "tags": {"common": ["ai", "internal"], "feature": "story", "task": "subtask"},
    "department": "AI",
    "end": "2027-01-15",
    "due_local_time": "10:00",
    "time_zone": "UTC",
}


def story(ref, title):
    owner_repo, number = ref.split("#")
    return {
        "ref": ref,
        "title": title,
        "url": f"https://github.com/{owner_repo}/issues/{number}",
    }


API7 = story("sample-org/api#7", "Add a status line")
API30 = story(
    "sample-org/api#30",
    "Fix the retry delay, which is too long when the queue is empty...",
)
WEB2 = story("sample-org/web#2", "Page loads twice")
WEB12 = story("other-org/web#12", "Remove the old banner")


def task(person_id, person, stories):
    return {
        "key": ["task", "coordinators", person_id],
        "feature": "Lanterns and harbors",
        "person": person,
        "parent": HEAD,
        "stories": stories,
    }


FEATURE_ITEM = {
    "key": ["feature", "coordinators"],
    "feature": "Lanterns and harbors",
    "stories": [API7, API30, WEB2],
    "person_counts": [["Ada", 2], ["Ben", 1]],
}
FEATURE_BLOCK = {
    "what_why": "Our coordinator is the program that picks up approved work. This feature closes the gaps that lose track of it."
}
ADA = task("ada", "Ada", [API7])
ADA_BLOCK = {
    "what_why": "The status line is the one place a person sees what the coordinator did last. This work makes it show the last run.",
    "acceptance": ["The status line shows the last run"],
}
BEN = task("ben", "Ben", [WEB12, API30, API7, WEB2])
BEN_BLOCK = {
    "what_why": "Retries are how a stopped job starts again. This work fixes the delay between tries and the places that give up too early.",
    "acceptance": [
        "The retry delay is the one the notes ask for",
        "No job gives up before its third try",
    ],
}
CY_CLOSED = task("cy", "Cy", [dict(API7, github_state="closed"), WEB2])
CY_PLAIN = task("cy", "Cy", [API7, WEB2])
CY_BLOCK = {
    "what_why": "Reports are how the team sees what finished. This work keeps the report and the board in step.",
    "acceptance": ["The report lists every closed issue"],
}

# One case per golden: (golden file, template, item, block, the value each marker takes, written out by hand).
SHARED = {
    "ITERATION": "iteration 9",
    "FEATURE": "Lanterns and harbors",
    "STATUS": "to do",
    "PRIORITY": "high",
    "DEPARTMENT": "AI",
    "DUE": DUE,
}


def values_for(kind, extra):
    tags = "ai, internal, story" if kind == "feature" else "ai, internal, subtask"
    return {**SHARED, "TAGS": tags, **extra}


CASES = {
    "feature": (
        "item-feature.md",
        PARENT,
        FEATURE_ITEM,
        FEATURE_BLOCK,
        values_for(
            "feature",
            {
                "ITEM_PREFIX": "Sample",
                "WHAT_WHY": FEATURE_BLOCK["what_why"],
                "ISSUE_COUNT": "3",
                "ISSUES_WORD": "issues",
                "PERSON_COUNTS": "Ada 2, Ben 1",
                "SYNC_REFERENCE": SYNC_PREFIX + '"feature", "coordinators", null]',
            },
        ),
    ),
    "one": (
        "item-task-one-issue.md",
        SUBTASK,
        ADA,
        ADA_BLOCK,
        values_for(
            "task",
            {
                "PERSON": "Ada",
                "PARENT": HEAD,
                "WHAT_WHY": ADA_BLOCK["what_why"],
                "ISSUE_COUNT": "1",
                "ISSUES_WORD": "issue",
                "ISSUE_LINES": "- api #7: Add a status line - https://github.com/sample-org/api/issues/7",
                "ACCEPTANCE_LINES": "- The status line shows the last run",
                "SYNC_REFERENCE": SYNC_PREFIX + '"task", "coordinators", "ada"]',
            },
        ),
    ),
    "many": (
        "item-task-many-issues.md",
        SUBTASK,
        BEN,
        BEN_BLOCK,
        values_for(
            "task",
            {
                "PERSON": "Ben",
                "PARENT": HEAD,
                "WHAT_WHY": BEN_BLOCK["what_why"],
                "ISSUE_COUNT": "4",
                "ISSUES_WORD": "issues",
                "ISSUE_LINES": "\n".join(
                    [
                        "- api #7: Add a status line - https://github.com/sample-org/api/issues/7",
                        "- api #30: Fix the retry delay, which is too long when the queue is empty... - https://github.com/sample-org/api/issues/30",
                        "- web #2: Page loads twice - https://github.com/sample-org/web/issues/2",
                        "- web #12: Remove the old banner - https://github.com/other-org/web/issues/12",
                    ]
                ),
                "ACCEPTANCE_LINES": "- The retry delay is the one the notes ask for\n- No job gives up before its third try",
                "SYNC_REFERENCE": SYNC_PREFIX + '"task", "coordinators", "ben"]',
            },
        ),
    ),
    "closed": (
        "item-task-closed-issue.md",
        SUBTASK,
        CY_CLOSED,
        CY_BLOCK,
        values_for(
            "task",
            {
                "PERSON": "Cy",
                "PARENT": HEAD,
                "WHAT_WHY": CY_BLOCK["what_why"],
                "ISSUE_COUNT": "2",
                "ISSUES_WORD": "issues",
                "ISSUE_LINES": "\n".join(
                    [
                        "- api #7: Add a status line - https://github.com/sample-org/api/issues/7",
                        "- web #2: Page loads twice - https://github.com/sample-org/web/issues/2",
                    ]
                ),
                "ACCEPTANCE_LINES": "- The report lists every closed issue",
                "SYNC_REFERENCE": SYNC_PREFIX + '"task", "coordinators", "cy"]',
            },
        ),
    ),
}


def fill(template, values):
    """The template with only its ``{{NAME}}`` markers replaced, one pass, by values written out in the test."""
    return re.sub(r"\{\{([^{}\n]*)\}\}", lambda m: values[m.group(1)], template)


def run(case, **override):
    _, template, item, block, _ = CASES[case]
    return texts.render(
        override.get("item", item),
        override.get("block", block),
        override.get("facts", FACTS),
        override.get("template", template),
    )


def render_text(case, **override):
    return run(case, **override)["text"]


# --------------------------------------------------------------------------- the template files
@pytest.mark.parametrize("name", ["item-parent.md", "item-subtask.md"])
def test_the_template_files_are_plain_class_b_text(name):
    text = (TEMPLATES / name).read_text(encoding="utf-8")
    lines = text.split("\n")
    assert lines[0].startswith("### {{") and lines[1] == "" and lines[3] == ""
    assert text.endswith("\n") and not text.endswith("\n\n")
    assert not [line for line in lines if line[:1].isspace()], (
        "every line starts at the margin"
    )
    assert not any(line.startswith("Status") for line in lines), (
        "no Status line in a class B template"
    )
    assert "\u2014" not in text and "\u2013" not in text
    assert not re.search(r"@@|RF_PLACEHOLDER", text)


def test_each_template_holds_exactly_the_markers_its_kind_is_filled_with():
    assert set(re.findall(r"\{\{([^{}]*)\}\}", SUBTASK)) == texts.MARKERS["task"]
    assert set(re.findall(r"\{\{([^{}]*)\}\}", PARENT)) == texts.MARKERS["feature"]


# --------------------------------------------------------------------------- golden bytes
@pytest.mark.parametrize("case", sorted(CASES))
def test_a_rendering_is_its_golden_file_byte_for_byte(case):
    golden = (GOLDEN / CASES[case][0]).read_bytes()
    assert render_text(case).encode("utf-8") == golden


@pytest.mark.parametrize("case", sorted(CASES))
def test_a_rendering_is_its_template_with_only_the_markers_replaced(case):
    _, template, _, _, values = CASES[case]
    assert render_text(case) == fill(template, values)
    assert (GOLDEN / CASES[case][0]).read_text(encoding="utf-8") == fill(
        template, values
    )


def test_one_issue_says_issue_and_many_say_issues():
    one = render_text("one")
    assert one.splitlines()[0].endswith("(1 issue)")
    assert "\nGitHub issue (1):\n" in one and "\nGitHub issues (" not in one
    many = render_text("many")
    assert many.splitlines()[0].endswith("(4 issues)")
    assert "\nGitHub issues (4):\n" in many
    assert "\n3 GitHub issues in this feature (" in render_text("feature")


def test_many_issues_are_sorted_by_repository_name_then_number_and_not_by_owner_or_text():
    lines = [
        x for x in render_text("many").splitlines() if x.startswith("- ") and " #" in x
    ]
    assert [re.match(r"- (\S+) #(\d+):", line).groups() for line in lines] == [
        ("api", "7"),
        ("api", "30"),
        ("web", "2"),
        ("web", "12"),
    ]
    assert "other-org" in lines[3] and "sample-org" in lines[2]
    assert not any(line.startswith("- sample-org") for line in lines), (
        "the repository name has no owner"
    )


def test_an_issue_closed_on_github_leaves_the_entry_bytes_unchanged():
    closed = render_text("closed")
    assert closed == render_text("closed", item=CY_PLAIN)
    assert closed.encode("utf-8") == (GOLDEN / "item-task-closed-issue.md").read_bytes()
    assert "github_state" not in closed


def test_the_goldens_pass_the_id_scan():
    # the calendar year of the due phrase is a four-digit token, so the whole file is scanned non-strict
    # (see deviations.md) and a copy without the phrase is scanned strict
    for path in sorted(GOLDEN.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        assert string_problems(text, strict=False) == []
        assert DUE in text
        assert string_problems(text.replace(DUE, "the due time"), strict=True) == [], (
            path.name
        )


# --------------------------------------------------------------------------- name and description
@pytest.mark.parametrize("case", sorted(CASES))
def test_name_and_description_are_line_one_and_line_five_onward(case):
    result = run(case)
    text = result["text"]
    lines = text.split("\n")
    assert lines[0].startswith("### ") and result["name"] == lines[0][len("### ") :]
    assert lines[1] == "" and lines[3] == ""
    assert result["markdown_description"] == "\n".join(lines[4:]).removesuffix("\n")
    assert not result["markdown_description"].endswith("\n")
    assert text == "\n".join(lines[:4]) + "\n" + result["markdown_description"] + "\n"
    assert lines[4] == CASES[case][3]["what_why"]
    assert set(result) == {"text", "name", "markdown_description"}


def test_the_name_lines_follow_the_two_patterns_of_the_team_file():
    assert run("feature")["name"] == HEAD
    assert run("one")["name"] == "Ada: iteration 9, Lanterns and harbors (1 issue)"
    assert run("many")["name"] == "Ben: iteration 9, Lanterns and harbors (4 issues)"


# --------------------------------------------------------------------------- the Sync reference paragraph
@pytest.mark.parametrize("case", ["one", "many", "closed"])
def test_a_task_sync_reference_is_its_own_paragraph_just_before_the_time_line(case):
    paragraphs = render_text(case).split("\n\n")
    _, _, item, _, _ = CASES[case]
    expected = journal.recovery_line(
        "sample", "sample-iteration-9", "task", "coordinators", item["key"][2]
    )
    assert paragraphs[-2] == expected
    assert paragraphs[-1] == TIME_LINE + "\n"
    assert render_text(case).count("Sync reference: ") == 1
    assert journal.parse_recovery_line(paragraphs[-2]) == [
        "sample",
        "sample-iteration-9",
        "task",
        "coordinators",
        item["key"][2],
    ]


def test_a_feature_sync_reference_is_its_last_paragraph_and_names_no_person():
    paragraphs = render_text("feature").split("\n\n")
    expected = journal.recovery_line(
        "sample", "sample-iteration-9", "feature", "coordinators", None
    )
    assert paragraphs[-1] == expected + "\n"
    assert journal.parse_recovery_line(paragraphs[-1])[4] is None
    assert TIME_LINE not in render_text("feature")


# --------------------------------------------------------------------------- how the markers are filled
def test_markers_take_their_values_from_the_facts():
    facts = dict(
        FACTS,
        priority=4,
        end="2027-03-05",
        due_local_time="04:00",
        time_zone="America/Chicago",
    )
    facts["tags"] = {"common": ["one"], "feature": "story", "task": "subtask"}
    line = render_text("one", facts=facts).split("\n")[2]
    assert line == (
        "Assignee: Ada. Parent: "
        + HEAD
        + ". Status to do, priority low, tags one, subtask, "
        "Department AI, due 5 March 2027 at 04:00 America/Chicago."
    )
    assert (
        render_text("feature", facts=dict(FACTS, priority=2))
        .split("\n")[2]
        .count("priority high")
        == 1
    )


def test_the_iteration_title_is_used_with_its_first_letter_in_lower_case():
    facts = dict(FACTS, iteration_title="Iteration 9")
    assert run("many", facts=facts)["name"].startswith("Ben: iteration 9, ")
    assert run("feature", facts=dict(FACTS, iteration_title="iteration 9"))[
        "name"
    ].endswith("iteration 9: Lanterns and harbors")


def test_a_value_that_looks_like_a_marker_is_never_filled_a_second_time():
    block = dict(ADA_BLOCK, what_why="Keep the {{PERSON}} text as it is.")
    assert "\nKeep the {{PERSON}} text as it is.\n" in render_text("one", block=block)


def test_the_template_is_not_changed_and_the_inputs_are_not_changed():
    before = copy.deepcopy((BEN, BEN_BLOCK, FACTS))
    render_text("many")
    assert (BEN, BEN_BLOCK, FACTS) == before


# --------------------------------------------------------------------------- a template that drifted
def reasons(case, template):
    with pytest.raises(texts.TextError) as raised:
        render_text(case, template=template)
    return raised.value.reason


def test_a_template_with_one_marker_more_is_refused_as_unexpected():
    assert reasons("one", SUBTASK + "\n{{EXTRA}}\n") == "unexpected"
    assert (
        reasons("feature", PARENT.replace("due {{DUE}}", "due {{DUE}} {{PERSON}}"))
        == "unexpected"
    )


def test_a_template_with_one_marker_fewer_is_refused_as_unexpected():
    assert reasons("one", SUBTASK.replace("Parent: {{PARENT}}. ", "")) == "unexpected"
    assert (
        reasons("feature", PARENT.replace(" ({{PERSON_COUNTS}})", "")) == "unexpected"
    )
    assert (
        reasons("one", SUBTASK.replace("{{SYNC_REFERENCE}}", "Sync reference: none"))
        == "unexpected"
    )


def test_a_template_with_a_misspelt_marker_is_refused_as_unexpected():
    assert reasons("one", SUBTASK.replace("{{DUE}}", "{{DEU}}")) == "unexpected"
    assert reasons("one", SUBTASK.replace("{{DUE}}", "{{ DUE }}")) == "unexpected"
    assert reasons("one", SUBTASK.replace("{{DUE}}", "{{due}}")) == "unexpected"
    assert (
        reasons("feature", PARENT.replace("{{ITEM_PREFIX}}", "{{ITEM_PREFIXES}}"))
        == "unexpected"
    )


def test_a_template_with_a_stray_brace_is_refused_as_unexpected():
    assert reasons("one", SUBTASK.replace("{{DUE}}", "{{DUE}")) == "unexpected"
    assert reasons("one", SUBTASK + "tail }}\n") == "unexpected"


def test_a_template_of_the_other_kind_is_refused_as_unexpected():
    assert reasons("one", PARENT) == "unexpected"
    assert reasons("feature", SUBTASK) == "unexpected"


def test_an_item_key_of_an_unknown_kind_is_refused_as_unexpected():
    item = dict(ADA, key=["probe", "coordinators"])
    with pytest.raises(texts.TextError) as raised:
        texts.render(item, ADA_BLOCK, FACTS, SUBTASK)
    assert raised.value.reason == "unexpected"


def test_a_template_that_does_not_start_with_the_name_line_is_refused():
    assert reasons("one", SUBTASK.replace("### ", "## ", 1)) == "unexpected"


@pytest.mark.parametrize(
    "broken",
    [
        # a missing part: the fixed line that points at the issues
        lambda t: t.replace(
            "All instructions, results and discussion are on the GitHub issues linked below.\n\n",
            "",
        ),
        # a missing part: the time line
        lambda t: t.replace("\n\n" + TIME_LINE + "\n", "\n"),
        # an extra part
        lambda t: t.replace(
            "Acceptance criteria:", "Remember to log time.\n\nAcceptance criteria:"
        ),
        # a part that moved: the Sync reference paragraph after the time line
        lambda t: t.replace(
            "{{SYNC_REFERENCE}}\n\n" + TIME_LINE + "\n",
            TIME_LINE + "\n\n{{SYNC_REFERENCE}}\n",
        ),
        # a changed fixed word
        lambda t: t.replace("Acceptance criteria:", "Acceptance criterion:"),
    ],
)
def test_a_template_with_a_part_missing_extra_or_moved_fails_the_golden_comparison(
    broken,
):
    drifted = broken(SUBTASK)
    assert drifted != SUBTASK
    golden = (GOLDEN / "item-task-one-issue.md").read_bytes()
    assert render_text("one", template=drifted).encode("utf-8") != golden
    assert render_text("one").encode("utf-8") == golden


def test_the_feature_template_with_a_part_missing_fails_the_golden_comparison():
    drifted = PARENT.replace(
        "- Anything left over is written on its GitHub issue\n", ""
    )
    golden = (GOLDEN / "item-feature.md").read_bytes()
    assert drifted != PARENT
    assert render_text("feature", template=drifted).encode("utf-8") != golden
    assert render_text("feature").encode("utf-8") == golden


def test_the_skill_text_of_this_module_holds_no_dash_character():
    source = (SKILL / "scripts" / "lib" / "texts.py").read_text(encoding="utf-8")
    assert "\u2014" not in source and "\u2013" not in source
    for path in GOLDEN.glob("*.md"):
        assert "\u2014" not in path.read_text(encoding="utf-8")
        assert "\u2013" not in path.read_text(encoding="utf-8")
