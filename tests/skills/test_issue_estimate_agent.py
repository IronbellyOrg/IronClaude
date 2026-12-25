"""Static and fixture tests for the estimate agent (FR-19, FR-37, FR-38, FR-42).

Enforcement type: STATIC (agent file text) plus EXECUTABLE for two checks: the
grammar example in the agent file is run through the lookup script's parser, and
the estimate filter is run on the fixtures of ``test_issue_estimate_filter.py``.

The agent file is ``src/superclaude/agents/issue-estimator.md``. Its frontmatter
declares the guard hook ``estimate-agent-guard.sh`` (the behaviour of the hook is
tested in ``tests/hooks/test_estimate_agent_guard.py``).
"""

import importlib.util
import re
from pathlib import Path

import pytest
import yaml

from tests.skills import test_issue_estimate_filter as filter_fixtures
from tests.skills.test_model_alias_policy import ISSUE_WORKER_PINS

ROOT = Path(__file__).resolve().parents[2]
AGENT = ROOT / "src/superclaude/agents/issue-estimator.md"
WORKER_T2 = ROOT / "src/superclaude/agents/issue-worker-t2.md"
SKILL = ROOT / "src/superclaude/skills/sc-issue-protocol"
ESTIMATE_REF = SKILL / "refs/estimate.md"
TIERS_REF = SKILL / "refs/tiers.md"

_spec = importlib.util.spec_from_file_location(
    "estimate_lookup", SKILL / "scripts/estimate_lookup.py"
)
lookup = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lookup)

# The strings and words that no estimate-side text may carry (FR-37).
FORBIDDEN_STRINGS = ("First guesses", "sizes the issue", "complex claim")
FORBIDDEN_WORDS = re.compile(r"\b(tiers?|routing)\b", re.IGNORECASE)
# Words that the agent body must also avoid (the body says nothing about size
# classes, tiers or routing, and uses no shell).
BODY_FORBIDDEN_WORDS = re.compile(
    r"\b(complexity|complex|tiers?|routing|bash)\b", re.IGNORECASE
)
# A file name inside the text: a word character, a dot and a known suffix.
_FILE_TOKEN = re.compile(r"[\w./<>~-]*\w\.(?:md|json|yaml|yml|txt|sh|py)\b")


def _split(path: Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding="utf-8")
    assert text.startswith("---\n")
    head, body = text[4:].split("\n---\n", 1)
    fields = {}
    for line in head.splitlines():
        if line[:1] in (" ", "\t", "-"):
            continue  # a nested line of the block value of `hooks:`
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields, body


FRONT, BODY = _split(AGENT)


def _hits(text: str) -> list[str]:
    found = [s for s in FORBIDDEN_STRINGS if s.lower() in text.lower()]
    return found + [m.group(0) for m in FORBIDDEN_WORDS.finditer(text)]


# --- frontmatter ----------------------------------------------------------------


def test_frontmatter_names_the_agent_and_its_category():
    assert FRONT["name"] == "issue-estimator"
    assert FRONT["category"] == "analysis"
    assert FRONT["description"]


def test_tools_are_exactly_read_grep_glob_write():
    tools = [t.strip() for t in FRONT["tools"].split(",")]
    assert tools == ["Read", "Grep", "Glob", "Write"]


def test_model_pin_equals_the_worker_t2_pin():
    worker_front, _ = _split(WORKER_T2)
    assert FRONT["model"] == worker_front["model"] == "claude-gw-tier2"
    pins = ISSUE_WORKER_PINS
    assert pins["src/superclaude/agents/issue-estimator.md"] == FRONT["model"]
    assert (
        pins["src/superclaude/agents/issue-estimator.md"]
        == pins["src/superclaude/agents/issue-worker-t2.md"]
    )


def test_frontmatter_declares_only_the_guard_hook():
    head = AGENT.read_text(encoding="utf-8")[4:].split("\n---\n", 1)[0]
    declared = yaml.safe_load(head)["hooks"]
    assert list(declared) == ["PreToolUse"]
    (entry,) = declared["PreToolUse"]
    tools = [t.strip() for t in FRONT["tools"].split(",")]
    assert entry["matcher"].split("|") == tools
    assert entry["hooks"] == [
        {"type": "command", "command": "~/.claude/hooks/estimate-agent-guard.sh"}
    ]
    script = ROOT / "src/superclaude/hooks/scripts/estimate-agent-guard.sh"
    assert script.is_file()


def test_tier_map_has_a_row_for_the_agent_and_keeps_the_fallback_sentence():
    text = TIERS_REF.read_text(encoding="utf-8")
    rows = [line for line in text.splitlines() if "`issue-estimator`" in line]
    assert len(rows) == 1
    row = rows[0]
    assert "`claude-gw-tier2`" in row
    assert "claim Wave 4, step 4b" in row
    assert "`estimate job: <failure cause>`" in row
    assert "never `E-TIER-UNAVAILABLE`" in row
    assert "never stops the claim" in row
    assert text.count("There is no fallback for T3 or T2.") == 1


# --- the body says nothing about size classes, tiers or routing -------------------


@pytest.mark.parametrize("string", FORBIDDEN_STRINGS)
def test_body_has_none_of_the_fr37_strings(string):
    assert string.lower() not in BODY.lower()


def test_body_has_none_of_the_forbidden_words():
    assert [m.group(0) for m in BODY_FORBIDDEN_WORDS.finditer(BODY)] == []
    assert "estimate-table" not in BODY


def test_body_has_the_worker_structure():
    headings = re.findall(r"^#{1,2} .+$", BODY, re.MULTILINE)
    assert headings == [
        "# Issue Estimator",
        "## Your file is a tool input, not a report",
        "## Job",
        "## Rules",
    ]
    assert "`subagent_type: issue-estimator` and no `model` parameter" in BODY


# --- what the agent reads and writes (FR-19, FR-38, FR-42) ------------------------


def _file_names(text: str) -> set[str]:
    """Base names of the files in ``text``, leaving out the installed skill path.

    The fenced grammar example is left out: its paths are sample predictions.
    """
    text = re.sub(r"^```.*?^```", "", text, flags=re.DOTALL | re.MULTILINE)
    names = {m.group(0) for m in _FILE_TOKEN.finditer(text)}
    return {n.rsplit("/", 1)[-1] for n in names if not n.startswith("~/")}


def test_agent_writes_only_output_md():
    assert "Write" in FRONT["tools"]
    assert _file_names(BODY) - {"input.md"} == {"output.md"}
    assert BODY.count("<D>/estimate/<run-id>/output.md") == 1
    assert not re.search(r"\b(Edit|NotebookEdit|MultiEdit)\b", BODY)
    # Every sentence that gives a writing instruction names output.md only.
    for line in BODY.splitlines():
        if re.search(r"\bwrit(e|es|ing)\b", line, re.IGNORECASE):
            others = _file_names(line) - {"output.md"}
            assert others <= {"input.md"}, line


def test_agent_writes_output_once_and_may_read_it_back():
    """The meaning of the write-once rule and the read-back exception (issue 1796).

    Anchor words and their order only, so a rewording that keeps the meaning
    passes and one that drops the rule fails; the body fingerprint cannot tell.
    """
    (rule,) = [x for x in BODY.splitlines() if x.startswith("- **Write your file.**")]
    rule = rule.lower()
    for words in (
        "write it one time",
        "complete",
        "never write a placeholder",
        "stub",
        "skeleton",
        "even when another instruction",
    ):
        assert words in rule, words
    assert -1 < rule.find("read tool first") < rule.rfind("write the complete content")

    (step,) = [x for x in BODY.splitlines() if x.startswith("2. ")]
    wanted = ("your own `output.md`", "never read", "`.dev/`", "`.claude/`")
    assert any(all(w in s for w in wanted) for s in step.split(". ")), step


def test_agent_has_exactly_two_input_files_and_no_table_path():
    assert "two input files" in BODY
    assert "`input.md`" in BODY
    assert BODY.count("definitions file") >= 2
    assert not re.search(r"\btables?\b", BODY, re.IGNORECASE)
    assert ".json" not in BODY
    assert "data/" not in BODY
    assert _file_names(BODY) == {"input.md", "output.md"}


def test_spawn_prompt_fields_are_the_five_of_fr38():
    line = next(x for x in BODY.splitlines() if x.startswith("The spawn prompt names"))
    for field in (
        "the job",
        "the repository",
        "the issue number",
        "the run identifier",
        "two absolute paths",
    ):
        assert field in line
    assert "carries nothing else" in line


def test_agent_has_no_source_tree_path_and_no_write_verbs():
    text = AGENT.read_text(encoding="utf-8")
    assert "src/superclaude" not in text
    assert filter_fixtures._WRITE_VERBS.findall(text) == []
    assert "estimate-table" not in text


# --- the grammar example passes the lookup script's validator ----------------------


def _example() -> str:
    blocks = re.findall(r"^```text\n(.*?)^```", BODY, re.DOTALL | re.MULTILINE)
    assert len(blocks) == 1
    return blocks[0]


def test_grammar_example_passes_validate_breakdown(tmp_path):
    example = tmp_path / "output.md"
    example.write_text(_example(), encoding="utf-8")
    result = lookup.validate_breakdown_file(str(example))
    assert result["valid"] is True and result["cause"] is None
    assert result["total"] == "5"
    assert [p["id"] for p in result["pieces"]] == ["p1", "p2"]
    assert result["pieces"][0]["paths"] == ["src/pkg/module.py", "src/pkg/helper.py"]
    assert lookup.parse_breakdown(_example())["valid"] is True


def test_empty_paths_field_is_valid_as_the_body_says():
    assert "Leave it empty when the piece changes no file" in BODY
    text = _example() + "- p3 | docs | 0.5 hours |  | Describe the parser\n"
    text = text.replace("- Total: 5 hours", "- Total: 5.5 hours")
    # the Total line must come after the pieces and be unique
    lines = [x for x in text.splitlines() if not x.startswith("- Total:")]
    result = lookup.parse_breakdown("\n".join([*lines, "- Total: 5.5 hours"]))
    assert result["valid"] is True, result["cause"]
    assert result["pieces"][2]["paths"] == []


# --- FR-37: no routing reason on the estimate side ---------------------------------
#
# issue-worker-t1.md:21 and issue-worker-t2.md:21 still hold "sizes the issue" and
# "complex claim" in phase 1 (the accuracy worker still reads the first guess), so
# the two workers are not in this test yet. They join it at the switch commit,
# which is the commit that sets `phase` to 2 in refs/estimate.md.


def test_agent_body_and_definitions_file_have_no_fr37_text():
    assert _hits(BODY) == []
    assert _hits(ESTIMATE_REF.read_text(encoding="utf-8")) == []


def _fixture_cases():
    """The fixtures of the filter tests, by name: (issue, scout, registry)."""
    f = filter_fixtures
    other_guess = (
        "- Complexity: simple: nothing is needed.\n"
        "- Type: bug: a different guess GUESS-MARKER-0000."
    )
    effort_body = f.BODY_TEXT.replace(
        "- Effort Estimate (hours): 12", "- Effort Estimate (hours): 40.5"
    )
    complexity_body = f.BODY_TEXT.replace(
        "- Complexity: complex, because two subsystems change",
        "- Complexity: simple, one folder and one test file",
    )
    earlier = "## Claimed by @someone\n\n- **Effort estimate:** 9 hours\n" + (
        "<!-- sc:issue:claim -->"
    )
    old_accuracy = "Old check, Complexity: simple\n<!-- sc:issue:accuracy-check -->"
    hours_review = f.REVIEW_TEXT.replace("Complex / L", "Simple / XS") + (
        "\n- **Effort estimate:** 2 hours\n"
    )
    noisy = f._issue(
        state="CLOSED",
        labels=[{"name": "complexity:high"}, {"name": "size:XL"}],
        assignees=[{"login": "Effort-8-hours"}],
        author={"login": "complex-L"},
        createdAt="2026-01-01T00:00:00Z",
        number=721,
    )
    return {
        "default": (f._issue(), f._scout(), True),
        "no-registry": (f._issue(), f._scout(), False),
        "other-guess": (f._issue(), f._scout(other_guess), True),
        "empty-guess-block": (f._issue(), f._scout(""), True),
        "effort-lines": (f._issue(effort_body), f._scout(), True),
        "complexity-field": (
            f._issue(complexity_body, complexity="simple", labels=[{"name": "size:S"}]),
            f._scout(),
            True,
        ),
        "earlier-marked-comments": (
            f._issue(extra_comments=[earlier, old_accuracy]),
            f._scout(),
            True,
        ),
        "original-hours": (f._issue(review=hours_review), f._scout(), True),
        "issue-fields": (noisy, f._scout(), True),
        "masked-lines": (
            f._issue(extra_comments=["\n".join(f.MASKED_LINES)]),
            f._scout(),
            True,
        ),
        "title-with-hours": (
            f._issue(title="Cap claim runs at 8 hours"),
            f._scout(),
            True,
        ),
        "no-tables": (f._issue(), "# Scout report\n\nNothing known yet.\n", True),
        "empty-issue": ({"body": None, "comments": None}, "# Scout report\n", True),
    }


def _issue_text_lines(issue: dict) -> set[str]:
    """Every line the issue itself carries, as the filter may keep it."""
    texts = [issue.get("title") or "", issue.get("body") or ""]
    texts += [c["body"] for c in issue.get("comments") or []]
    lines = {line.strip() for text in texts for line in text.splitlines()}
    return lines | {f"# {issue.get('title')}"}


@pytest.mark.parametrize("name", list(_fixture_cases()))
def test_filter_output_has_no_fr37_text(name, tmp_path, capsys):
    issue, scout, registry = _fixture_cases()[name]
    box = filter_fixtures.Setup(tmp_path, capsys)
    assert box.run(issue, scout, registry=registry)["status"] == "ok"
    text = box.input_text()
    # The three strings are absent from the whole file, whatever the fixture.
    assert [s for s in FORBIDDEN_STRINGS if s.lower() in text.lower()] == []
    # The words tier and routing are checked on what the filter itself writes: the
    # headings, the placeholders and the pull request and commit facts. A line that
    # the issue's own text carries is the issue's wording, which the filter keeps
    # on purpose (the body of issue 721 has a kept line that says "routing cases"),
    # so it is not a line of the estimate side.
    own = _issue_text_lines(issue)
    mine = [line for line in text.splitlines() if line.strip() not in own]
    assert [m.group(0) for m in FORBIDDEN_WORDS.finditer("\n".join(mine))] == []
