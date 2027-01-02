"""Regression checks for the shipped templates and examples (issue 1785).

A new file, outside the issue's allowed list, because no existing test covers what
the shipped templates and examples contain.
"""

import re
from pathlib import Path

import pytest
import yaml

from superclaude.cli.install_templates import list_available_templates

SRC = Path(__file__).resolve().parents[2] / "src" / "superclaude"
TEMPLATES = SRC / "templates"
RELEASE_SPECS = (
    TEMPLATES / "documents" / "release-spec-template.md",
    SRC / "examples" / "release-spec-template.md",
)


def _spec_types(text):
    values = re.search(r"^spec_type: \{\{SC_PLACEHOLDER:(.+?)\}\}", text, re.M).group(1)
    return values.split("_or_")


@pytest.mark.parametrize("path", RELEASE_SPECS, ids=lambda p: p.parent.name)
def test_release_spec_types_are_complete(path):
    text = path.read_text(encoding="utf-8")
    values = _spec_types(text)
    assert "product-requirements" in values and "docs" in values
    assert "SC_PLACEHOLDER: " not in text

    supported = re.search(r"Spec types supported\*\*: (.+)", text).group(1)
    assert [v.strip().lower().replace(" ", "_") for v in supported.split(",")] == values

    guided = re.findall(r"^> - \*\*(.+?)\*\*:", text, re.M)
    assert {g.lower().replace(" ", "_") for g in guided} == set(values)

    tags = dict(re.findall(r"^#+ ([\d.]+?)\.? .*\[CONDITIONAL: ([^\]]+)\]", text, re.M))
    for number, marked in tags.items():
        if number.startswith("5."):
            assert set(marked.split(", ")) <= set(tags["5"].split(", ")), number


def test_release_spec_copies_agree_on_types():
    installed, example = (
        _spec_types(p.read_text(encoding="utf-8")) for p in RELEASE_SPECS
    )
    assert installed == example


def test_design_template_holds_the_pipeline_fields():
    text = (TEMPLATES / "documents" / "tdd_template.md").read_text(encoding="utf-8")
    frontmatter = text.split("---")[1]
    for field in ("feature_id", "spec_type", "target_release"):
        assert re.search(rf"^{field}:", frontmatter, re.M), field
    assert "roadmap extraction" not in text.lower()
    assert "extraction step" not in text.lower()


def test_qa_agent_template_fails_only_on_blocking_findings():
    text = (TEMPLATES / "documents" / "agent_template_qa.md").read_text(
        encoding="utf-8"
    )
    assert "- **PASS** — No blocking finding" in text
    assert "- **FAIL** — Any blocking finding" in text
    assert "CRITICAL or IMPORTANT issue" not in text
    assert "(CRITICAL/IMPORTANT)" not in text
    assert "0 issues is suspect" not in text
    assert not re.search(r"rf-qa(-qualitative)?\.md lines", text)


def test_roadmap_template_names_no_removed_skill():
    text = (TEMPLATES / "documents" / "roadmap_template.md").read_text(encoding="utf-8")
    assert "task-builder" not in text and "ud83d" not in text
    assert not re.search(r"(?<![\w.])/(task|roadmap)(?![\w/-])", text)
    frontmatter = yaml.safe_load(text.split("---")[1])
    assert frontmatter["status"] == "🟡 Draft"


CHECKLIST = TEMPLATES / "documents" / "supplemental-doc-creation-checklist.md"
COMPANION = TEMPLATES / "documents" / "supplemental_doc_template.md"
# rules/core/file_conventions.md, "status" options.
STATUS_MARKERS = {
    "🔵 Backlog",
    "🟡 To Do",
    "🟠 Doing",
    "🔴 Blocked",
    "🟢 Done",
    "⚪ Cancelled",
}


def test_supplemental_templates_name_no_product():
    for path in (CHECKLIST, COMPANION):
        text = path.read_text(encoding="utf-8")
        for word in ("Docs_product", "GFxAI", "GFXAI", "TOML"):
            assert word not in text, (path.name, word)


def test_checklist_quotes_real_sections():
    text = CHECKLIST.read_text(encoding="utf-8")
    companion = COMPANION.read_text(encoding="utf-8")
    quoted = re.findall(r'"((?:#+|>) [^"]+)"', text)
    assert quoted
    for name in quoted + ["**Contract Table:**", "**What This Means for [Product]**"]:
        assert name in companion, name


def test_checklist_status_markers_are_the_standard_ones():
    markers = set(
        re.findall(
            r"[🔵🟡🟠🔴🟢⚪] (?:Backlog|To Do|Doing|Blocked|Done|Cancelled)",
            CHECKLIST.read_text(encoding="utf-8"),
        )
    )
    assert markers == STATUS_MARKERS


def test_checklist_uses_installed_paths_and_no_line_numbers():
    for line in CHECKLIST.read_text(encoding="utf-8").splitlines():
        first = line.find(".claude/templates/")
        if first >= 0:
            assert line[first - 2 : first] == "~/", line
        assert not re.search(r"\blines? \d", line), line


TASK_TEMPLATES = (
    "01_mdtm_template_generic_task.md",
    "02_mdtm_template_complex_task.md",
    "01_mdtm_template_generic_task__gfdoc.md",
)


def test_installed_templates_name_no_removed_builder():
    for name in list_available_templates():
        text = (TEMPLATES / name).read_text(encoding="utf-8")
        assert "task-builder" not in text and "persona-agent" not in text, name


@pytest.mark.parametrize("name", TASK_TEMPLATES)
def test_task_template_repairs(name):
    text = (TEMPLATES / "workflow" / name).read_text(encoding="utf-8")
    start = text.rindex("<!--", 0, text.index("PART 1: TASK BUILDING INSTRUCTIONS"))
    assert "PART 2: TASK FILE TEMPLATE" in text[start : text.index("-->", start)]
    for gone in (
        "anti-hallucination_task_completion_rules.md",
        "Verify all 4 directories",
        "All configuration validations completed",
        "\u26aa Blocked",
        "Step 1.4",
        "Steps 1.2-1.4",
        "DYNAMIC CONTENT START",
        "DYNAMIC CONTENT END",
        ".gfdoc/",
        ".roo/",
    ):
        assert gone not in text, gone
    assert "anti_hallucination_task_completion_rules.md" in text
    if name != TASK_TEMPLATES[2]:
        assert "DYNAMIC:START:" in text and "DYNAMIC:END:" in text
    correct = text[
        text.index("CORRECT PATTERN - Components First") : text.index(
            "INCORRECT PATTERN - Parent"
        )
    ]
    assert not re.search(r"- \[ \] (Verify|Create)\b", correct)
    part2 = text[text.index("-->", start) :]
    assert f"~/.claude/templates/workflow/{name}" in part2


def test_no_rule_points_to_the_extra_variant():
    for path in (SRC / "rules").rglob("*.md"):
        assert "generic_task__gfdoc" not in path.read_text(encoding="utf-8"), path


def test_installed_templates_name_no_removed_task_skill_or_project_only_path():
    for name in list_available_templates():
        text = (TEMPLATES / name).read_text(encoding="utf-8")
        assert not re.search(r"(?<![\w.])/task(?![\w/-])|rf:task(?![\w-])", text), name
        for line in text.splitlines():
            first = line.find(".claude/templates/")
            if first >= 0:
                assert line[first - 2 : first] == "~/", (name, line)


def test_research_examples_use_only_real_options():
    allowed = {
        "--depth": {"quick", "standard", "deep", "exhaustive"},
        "--strategy": {"planning", "intent", "unified"},
    }
    text = (SRC / "examples" / "deep_research_workflows.md").read_text(encoding="utf-8")
    lines = [line for line in text.splitlines() if line.startswith("/sc:research")]
    assert lines
    for line in lines:
        options = re.sub(r'"[^"]*"', "", line).split()[1:]
        assert len(options) % 2 == 0, line
        for flag, value in zip(options[::2], options[1::2]):
            assert value in allowed.get(flag, ()), line
